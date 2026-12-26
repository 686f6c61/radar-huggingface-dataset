# ngocchau-ai/Hy4.1-flash-NC-z3

## Resumen

Hy4.1-flash-NC-z3 es una versión experimental de la tabla de embeddings (lookup table) del modelo tencent/Hy4.1-flash, un modelo MoE de Tencent, publicada por ngocchau-ai. No es un modelo completo: el repositorio contiene únicamente la tabla comprimida, y requiere un "core" en formato GGUF con el resto de pesos para funcionar. La propuesta consiste en reducir la tabla original en BF16 (126,7 GB) a 15,84 GB mediante un proceso de compresión asimétrica propio de NgocChau-AI, una reducción de 8x respecto al BF16.

La pieza clave es `z3run`, una herramienta de espacio de usuario que presenta la tabla comprimida a llama.cpp como un fichero ordinario y decodifica solo las filas que se leen, sin desempaquetar nada a disco. El modelo resultante, combinado con un core de 2 bits (56,3 GB), ocupa 72,1 GB frente a los 183,0 GB de la versión BF16, lo que permite acercar un modelo de esta escala a máquinas con mucha RAM o almacenamiento rápido.

Es relevante porque explora una vía distinta a la cuantización clásica (quantización de pesos) para reducir el coste de memoria de tablas de embeddings grandes en modelos MoE, manteniendo compatibilidad con llama.cpp sin modificarlo. El autor lo marca explícitamente como lanzamiento experimental para evaluación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repo; arquitectura detallada no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en las pruebas se usaron ventanas de 256 tokens, no es la ventana del modelo) |
| Tipos de cuantizacion | El repositorio contiene tabla comprimida propietaria (formato `.z3`); el core de referencia es GGUF IQ2_M (2 bits) |
| Idiomas soportados | No disponibles |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | Tabla: `.z3` (comprimida, leída vía `z3run`); core: GGUF |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash, según los metadatos del repositorio. Este repositorio no entrena ni modifica el modelo: contiene exclusivamente una tabla de embeddings comprimida directamente desde los pesos originales de Tencent mediante el proceso de compresión asimétrica de NgocChau-AI (proyecto Tam, "Kén Tằm"). El paquete también incluye el binario `z3run` para Linux (x64) y un helper para Windows, que requiere el driver Dokan 2.

La validación de la tabla consistió en comprobar 19.904 filas en 311 posiciones frente a los pesos de Tencent, con todas las filas en su posición correcta (error medio 7,2%, peor 9,3%, medido como 1 - coseno²). Un detalle técnico importante: la tabla no conserva las longitudes de fila porque Hy4.1-flash normaliza cada fila tras leerla; no debe usarse con modelos que necesiten esas longitudes. El modelo base, según los tags, es MoE, pero la información proporcionada no detalla número de parámetros, capas ni proceso de entrenamiento.

## Capacidades

- Generación de texto (pipeline: text-generation).
- El modelo base es de tipo MoE con expertos, gestionables con `-cmoe` en llama.cpp para mantener expertos en RAM o disco.
- No se ha probado nada más que texto; el modelo de draft para decodificación especulativa no está incluido.
- No se han ejecutado benchmarks de tarea; las capacidades específicas del modelo base (código, matemáticas, etc.) no están verificadas en esta build.
- No hay información sobre tool calling, agentes, visión u otras modalidades en esta versión.

## Casos de uso

- Evaluación de compresión de embeddings: cargar la tabla y medir el cambio de perplejidad frente a la tabla BF16 de Tencent con un core fijo (procedimiento exacto descrito por el autor).
- Investigación sobre representación de tablas de embeddings: usar la tabla como sujeto de estudio para técnicas de compresión asimétrica, comparando métricas de error por fila.
- Prototipado de despliegue de modelos MoE en hardware limitado: probar llama.cpp con `-ngl 99 -cmoe` y validar la combinación de tabla comprimida + core 2-bit en una máquina con poca VRAM y suficiente disco.
- Reproducción y verificación: ejecutar `--check` sobre la tabla completa para confirmar la huella `4be1e15461afe66d` y la integridad de las filas.
- Desarrollo de herramientas compatibles: portar el formato `.z3` a motores alternativos (el autor señala que Cautreo aún no soporta esta arquitectura ni este formato, y pide contribuciones).
- Análisis de latencia con memoria insuficiente: estudiar el comportamiento de lectura de expertos desde disco (en la prueba del autor, 0,16 tok/s en generación con T4 y 13,6 GB de RAM).
- Benchmarking de rendimiento en NVMe/RAM abundante: el autor solicita reportes de máquinas con mucha RAM o NVMe rápido, donde este formato podría ser viable.

## Benchmarks y rendimiento

Cambio de perplejidad de la tabla comprimida frente a la tabla BF16 original, con el mismo core 2-bit, 32 ventanas de 256 tokens, en Tesla T4 (Colab, 15 GB GPU, 2 hilos CPU, 13,6 GB RAM), llama.cpp b13683 CUDA:

| Conjunto | Cambio de perplejidad | Nota |
|---|---|---|
| Matemáticas | +4,18% / -2,72% | Dos conjuntos |
| Vietnamita | +0,54% / -1,07% | |
| Código | +1,26% / +2,39% | |
| Wikitext | +2,23% / +0,69% | |
| Media geométrica (8 conjuntos) | +0,92% (8,6658 a 8,7452) | Intervalo 95%: -0,43% a +2,26% |

Velocidad (una ejecución de tres prompts):

| Tabla | Prompt | Generación |
|---|---|---|
| 4-bit Xylolabs (35,6 GB) | 1,01 tok/s | 0,17 tok/s |
| Esta tabla (15,84 GB) | 1,01 tok/s | 0,16 tok/s |

Notas del autor: estos números miden el error añadido por la tabla, no la pérdida del core 2-bit frente al modelo original; los textos son cortos (8.192 tokens), solo se probó un core y no hubo benchmarks de tarea. No hay benchmarks de tarea publicados en la información disponible.

## Requisitos de hardware

- Tamaño combinado: tabla 15,84 GB + core 2-bit 56,3 GB = 72,1 GB en disco (se recomiendan ~73 GB libres).
- VRAM: en las pruebas se cargaban hasta 13 GB en GPU con `-ngl 99 -cmoe`; el resto de expertos lee de RAM o disco.
- RAM: para velocidad utilizable, el autor recomienda 64 GB o más para retener el core de 56 GB (no probado por el autor).
- GPU: Tesla T4 (15 GB) usada en las pruebas; la combinación cabe parcialmente en GPU de 15 GB. No hay datos de H100, A100 o RTX 4090.
- Despliegue: llama.cpp b13681 o posterior, con `z3run` del repo o compilado desde el proyecto Tam. Linux necesita `fusermount3` (paquete fuse3); Windows requiere Dokan 2 y el helper solo se probó en una muestra pequeña, no con la tabla completa.
- Latencia y throughput: con 13,6 GB de RAM y expertos en disco, ~0,16 tok/s en generación y ~1,01 tok/s en prompt; los prompts individuales varían entre 0,14 y 0,19 tok/s. No se ha medido con RAM suficiente.
- El motor Cautreo (alternativa orientada a poca memoria) todavía no soporta Hy4.1-flash.

## Comparativa con modelos similares

| Elemento | Tabla BF16 Tencent | Tabla 4-bit Xylolabs (IQ2_M) | Esta tabla (`.z3`) |
|---|---|---|---|
| Tamaño de tabla | 126,7 GB | 35,6 GB | 15,84 GB |
| Total con core 2-bit | 183,0 GB | 91,9 GB | 72,1 GB |
| Licencia | Tencent Hy License | Tencent Hy License | Tencent Hy License |
| Uso | Referencia | Alternativa GGUF | Experimental |
| Herramienta | llama.cpp estándar | llama.cpp estándar | llama.cpp + `z3run` |

Comparativa de modelos completos de misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un lanzamiento experimental: el propio autor indica que no es para producción.
- No es un modelo autónomo: falta el core GGUF; el repo contiene solo la tabla.
- Solo se probó entrada de texto; no se incluye draft model para decodificación especulativa.
- El error de la tabla puede ser notable en algunos textos (hasta +4,18% de perplejidad en un conjunto de matemáticas) y el intervalo de confianza superior supera el +2%.
- No hay benchmarks de tarea; no deben asumirse las puntuaciones publicadas de Tencent para esta build.
- No conserva longitudes de fila; no debe usarse con modelos que las necesiten.
- El rendimiento en máquinas con poca RAM es muy lento (0,16 tok/s en T4 con 13,6 GB).
- El soporte en Windows solo se probó parcialmente; la tabla completa solo se ejecutó en Linux.
- Licencia tencent-hy-license: el autor indica que se distribuye bajo la misma licencia que tencent/Hy4.1-flash; revisar restricciones de uso comercial en el fichero LICENSE.
- Cautreo no puede ejecutar Hy4.1-flash todavía; el único motor funcional conocido es llama.cpp.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información disponible; aplican los del modelo base, no evaluados aquí.

## Enlaces

- [ngocchau-ai/Hy4.1-flash-NC-z3 (Hugging Face)](https://huggingface.co/ngocchau-ai/Hy4.1-flash-NC-z3)
- [tencent/Hy4.1-flash (modelo base)](https://huggingface.co/tencent/Hy4.1-flash)
- [Xylolabs/Hy4.1-flash-GGUF (core de referencia)](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF)
- [Proyecto Tam (fuente de z3run)](https://github.com/ngocchau-ai/tam)
- [Cautreo (motor para poca memoria)](https://github.com/ngocchau-ai/Cautreo)
- [Discusión pública del proyecto](https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3/discussions/1)
- [Dokan 2 (driver requerido en Windows)](https://github.com/dokan-dev/dokany/releases)
