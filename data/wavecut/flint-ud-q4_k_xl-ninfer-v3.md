# WaveCut/Flint-UD-Q4_K_XL-NInfer-v3

## Resumen

Flint UD-Q4_K_XL NInfer v3 es un artefacto cuantizado en formato `.ninfer` del modelo Flint, un mixto de expertos (MoE) de 39,8B parametros con unos 2,5B parametros activos por token, desarrollado por RecursiveSI y orientado a agentes de programacion. Lo publica WaveCut (usuario iamwavecut) y se deriva directamente del GGUF UD-Q4_K_XL de Unsloth, sin recuantizar: cada matriz conserva los bloques ggml del GGUF byte a byte y el motor los multiplica en su sitio.

El modelo esta pensado para tareas de generacion de codigo, razonamiento con cadena de pensamiento y llamadas a herramientas (tool calling con formato GLM-4.7), con soporte para agentes multi-paso. Su interes inmediato es practico: ofrece una via de despliegue en un unico archivo de 23,4 GiB (25.109.604.096 bytes) con la mitad de los parametros activos en cada paso, lo que lo hace viable en GPU de consumo con cuantizacion de 4 bits.

La advertencia principal es de ecosistema: el artefacto solo funciona con NInfer-all, el fork de NInfer mantenido por WaveCut, y no con el NInfer upstream ni con otros motores habituales (llama.cpp, vLLM, Ollama). Requiere builds a partir del commit `e1f2d961` y la familia Flint esta soportada desde el commit `25fda583`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 bloques: 35 de sliding window con 513 posiciones y RoPE, 14 de atencion completa sin codificacion posicional) |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible (ventana deslizante de 513 posiciones en 35 de los 49 bloques) |
| Tipos de cuantizacion | UD-Q4_K_XL; bloques internos Q8_0, Q5_K, Q4_K, IQ4_XS, IQ3_S, Q6_K y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor de NInfer-all), no GGUF ni safetensors |

Detalles de la mezcla interna: 47 bloques MoE con 256 expertos enrutados y 6 activos por token, puntuaciones sigmoid renormalizadas y un experto compartido de 1024 por bloque. Los bloques 0 y 1 usan MLP SwiGLU denso de 6144. La tabla de tokens y la cabeza no atada (150.144 tokens) estan en Q8_0; routers, normas, QK norms por cabeza y attention sinks en FP32. El archivo contiene 589 tensores: 293 FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K y 1 IQ3_S.

## Arquitectura y entrenamiento

Arquitectura MoE con atencion hibrida entre ventana deslizante (513 posiciones con RoPE) y atencion completa sin posicional, reparto 35/14 sobre 49 bloques. El enrutamiento usa 256 expertos por bloque con 6 activos, activaciones sigmoid renormalizadas y un experto compartido; el coste por token se queda en unos 2,5B parametros de los 39,8B totales. La tokenizer, el chat template y la configuracion de generacion provienen de `RecursiveSI/flint` en la revision `2a247be0`.

No se han publicado datos sobre volumen y composicion del dataset de entrenamiento, ni sobre si hubo RLHF, DPO u otras fases de ajuste, en la informacion disponible. Tampoco hay detalles sobre la innovacion de entrenamiento. Lo que si se documenta es la innovacion de inferencia: decodificacion especulativa por busqueda en contexto, canal separado para el razonamiento del modelo, salida estructurada, decisiones tipadas y ejecucion de los expertos enrutados en GPU, en memoria de host fijada (pinned) o leidos directamente del archivo.

## Capacidades

- Generacion de texto y razonamiento; el modelo devuelve su razonamiento en un canal propio (etiquetas think).
- Programacion y generacion de codigo, con foco declarado en agentes de coding.
- Tool calling en formato GLM-4.7, devuelto como OpenAI tool calls por el motor.
- Uso con agentes y razonamiento multi-paso.
- Salida estructurada y decisiones tipadas a nivel de motor.
- Reutilizacion de prefijo de prompt y entre una y 64 peticiones concurrentes.
- Decodificacion especulativa por busqueda en contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (solo text-generation).

## Casos de uso

- Asistentes de programacion integrados en el IDE: el modelo se invoca como backend de completado y chat con tool calling, y su canal de razonamiento separado evita mezclar deliberacion con el texto que ve el desarrollador.
- Pipelines de revision de codigo en CI/CD: dado su soporte de salida estructurada y decisiones tipadas, puede emitir veredictos parseables (aprobar, bloquear, pedir cambios) con justificacion en el canal de razonamiento.
- Agentes multi-paso con herramientas: la combinacion de tool calling estilo GLM-4.7 y ejecucion concurrente de hasta 64 peticiones permite orquestar bucles de agente sobre APIs de compilacion, test o repositorio.
- Despliegue self-hosted en GPU de consumo: el archivo unico de 23,4 GiB con cuantizacion de 4 bits y solo ~2,5B parametros activos hace viable la inferencia local sin depender de la nube.
- Prototipado de investigacion en enrutamiento MoE: el artefacto expone explicitamente la distribucion de expertos (256 por bloque, 6 activos) y permite alternar la ubicacion de los expertos enrutados entre GPU, memoria de host fijada y lectura desde disco para estudiar rendimientos y latencias.
- Atencion al cliente tecnica de dominio acotado: con prompt-prefix reuse y hasta 64 peticiones concurrentes, puede servir conversaciones tecnicas con el mismo prefijo de sistema sin recalcularlo.
- Generacion de codigo con razonamiento de larga cadena: el canal separado de pensamiento y la decodificacion especulativa reducen el coste de tareas donde el modelo delibera antes de escribir el parche.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 23,4 GiB; con cuantizacion Q4_K_XL, la carga completa exige al menos ese espacio, y de forma realista 24-32 GB de memoria total si se quieren margen para el contexto y los expertos enrutados.
- Los expertos enrutados pueden residir en GPU, en memoria de host fijada (pinned) o leerse directamente del archivo, lo que permite degradar progresivamente la VRAM a cambio de ancho de banda.
- GPU adecuadas: modelos con 24 GB o mas (serie RTX 3090/4090 y equivalentes) pueden ejecutar el modelo con expertos parcialmente en host; A100 40/80 GB y H100 80 GB permiten mantener conjuntos de expertos en GPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en configuraciones donde parte de los expertos se sirve desde memoria del sistema.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), instalado desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usar `cuda12.9` para Pascal y Volta). No funciona con NInfer upstream ni con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El motor declara soporte de una a 64 peticiones concurrentes con reutilizacion de prefijo de prompt y decodificacion especulativa por busqueda en contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint UD-Q4_K_XL NInfer v3 (este) | 39,8B (MoE) | ~2,5B | no disponible | Apache 2.0 | NInfer-all unicamente |
| RecursiveSI/flint (pesos base) | 39,8B (MoE) | ~2,5B | no disponible | Apache 2.0 | Hugging Face, formatos propios del modelo |
| unsloth/flint-GGUF (UD-Q4_K_XL) | 39,8B (MoE) | ~2,5B | no disponible | Apache 2.0 | GGUF; compatible con motores GGUF habituales |

No hay datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y compatibilidad de motores. No cifras de benchmark.

## Limitaciones y advertencias

- Dependencia dura de ecosistema: el archivo `.ninfer` solo lo lee NInfer-all; las builds de NInfer upstream lo rechazan. Requiere commit `e1f2d961` o posterior, porque builds anteriores decodifican algunos prompts como basura.
- La familia Flint solo existe en esa linea de desarrollo; la integracion en pipelines existentes implica adoptar un motor no estandar.
- No se han documentado sesgos conocidos, idiomas soportados ni evaluaciones de seguridad; el modelo no tiene datos publicados sobre alucinacion o fiabilidad factual.
- El uso de una ventana deslizante de 513 posiciones en 35 de los 49 bloques limita la fidelidad de contexto muy largo en esas capas, aunque los 14 bloques de atencion completa mitigan el efecto.
- La licencia Apache 2.0 permite uso comercial sin restricciones declaradas por parte del autor del artefacto, pero conviene revisar `NOTICE` y `SHA256SUMS` incluidos en el repositorio.
- Descargas bajas (1130) y cero likes en el momento del analisis: poca validacion comunitaria del artefacto concreto.
- El autor solicita patrocinio para costear las GPU de inferencia con las que prueba el motor; la continuidad del proyecto NInfer-all no esta garantizada por un soporte estable.
- El repositorio ocupa 25,1 GB, lo que exige prever espacio en disco para descargar y verificar (SHA-256 `601165e76d16a6e9abe46a0cbec007215b47936cc8085a463a872d9fc37d8d97`).

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-v3
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- GGUF de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Contacto y patrocinio: https://selit.ski/#contact
