# tlpinney/runbare-qwen4-35b-a3b

## Resumen

`runbare-qwen4-35b-a3b` es un empaquetado del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) cuantizado a aproximadamente 2,65 bits por peso en formato EXL3 y preparado para su uso con el servidor de modelos open source runbare, desarrollado por el usuario tlpinney. El repositorio no contiene pesos en formato convencional, sino un reparto en cuatro componentes: pesos EXL3 (12,6 GB), una tabla N-gram (20,8 GB), un modelo borrador DFlash (0,8 GB) y el tokenizador, con un total de unos 34 GB.

El objetivo del paquete es reducir el peso en memoria de un modelo MoE de 35.000 millones de parámetros para poder servirlo en Macs y GPU NVIDIA con un servidor ligero que carga el modelo bajo demanda y libera la memoria al terminar, compatible con clientes OpenAI, Ollama y Anthropic. Su relevancia es acotada: la propia model card advierte de que el paquete no se puede ejecutar todavía con la versión pública de runbare, porque requiere un motor que no forma parte de la distribución pública, por lo que los archivos están publicados únicamente como referencia.

El interés técnico reside en combinar cuantización EXL3 de muy baja precisión, una tabla N-gram pensada para leerse desde disco en lugar de cargarse en memoria y un modelo borrador de decodificación especulativa, todo bajo licencia Apache 2.0 tanto en el modelo base como en la cuantización y el borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repo: `qwen4_moe`) |
| Parametros totales | 35B (denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, aproximadamente 2,65 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 repacked para runbare + tabla N-gram + borrador DFlash; no safetensors ni GGUF |
| Tamano del repo | 34,2 GB (pesos 12,6 GB, N-gram 20,8 GB, borrador 0,8 GB) |
| Libreria | runbare |
| Descargas / likes | 74 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que la denominación indica 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta modelación no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones internas de atención, por lo que esos puntos quedan como no disponibles.

Lo específico de este repositorio es el empaquetado: los pesos se han cuantizado en EXL3 a unos 2,65 bits por peso (derivados de `turboderp/Qwen4-35B-A3B-exl3`) y se han repackado para runbare. La tabla N-gram del modelo original se separa en un archivo propio de 20,8 GB para que el motor pueda leerla desde disco en lugar de mantenerla residente en memoria. Además se incluye un modelo borrador DFlash de 0,8 GB (`RadixArk/Qwen4-35B-A3B-Dflash2`) destinado a acelerar la generación mediante decodificación especulativa, y que solo se emplea en el paquete Linux amd64.

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B (capacidades detalladas del base no disponibles en esta model card).
- Inferencia con decodificación especulativa mediante el modelo borrador DFlash, únicamente en el paquete Linux amd64.
- Ejecución en Macs y GPU NVIDIA a través del servidor runbare, con carga bajo demanda y liberación de memoria al terminar.
- Compatibilidad de API con clientes OpenAI, Ollama y Anthropic.
- Uso de tabla N-gram leída desde disco ("offload" a almacenamiento) para reducir la huella en memoria.
- Capacidades multilingües, tool calling, modo de razonamiento o visión: no disponibles.

## Casos de uso

- Evaluación de cuantizaciones de baja precisión: investigadores que quieran inspeccionar el reparto de EXL3, la tabla N-gram y el borrador DFlash pueden usar el repo como referencia, aunque no puedan ejecutarlo todavía con la versión pública de runbare.
- Servidor local en Mac con clientes tipo Ollama: mediante runbare, un flujo que ya use `bare pull` / `bare import --from-ollama` puede apuntar a modelos empaquetados de este tipo cuando el motor esté disponible, manteniendo la memoria libre entre peticiones.
- Integración con SDK de OpenAI: al ser compatible con clientes OpenAI, se puede probar en aplicaciones existentes sin reescribir el cliente; útil para validar formatos de API antes de migrar el modelo definitivo.
- Pruebas de decodificación especulativa: el paquete Linux amd64 con el borrador DFlash permite medir la ganancia de velocidad frente a la generación estándar con un modelo MoE de gran tamaño.
- Prototipos de despliegue de bajo perfil en tarjeta de consumo: los pesos EXL3 de 12,6 GB son el componente que carga en memoria, lo que permite experimentar en GPU con menos de 24 GB cuando el motor esté operativo.
- Archivado y trazabilidad de artefactos cuantizados: el repo documenta de forma explícita las fuentes de cada componente y sus licencias, útil para auditorías de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos EXL3 ocupan 12,6 GB; la tabla N-gram de 20,8 GB se lee desde disco según la model card, por lo que no debería requerir VRAM adicional, aunque sí espacio en disco de 34 GB.
- VRAM mínima estimada para pesos en memoria: por encima de 12,6 GB, sin cifras oficiales publicadas.
- GPU recomendadas: no disponibles; la model card menciona Macs y GPU NVIDIA como plataformas soportadas por runbare.
- GPU de consumo: no disponible de forma explícita; el tamaño de pesos sugiere compatibilidad con GPUs de 16 GB o más, pero no hay confirmación del autor.
- Opciones de despliegue: runbare (versión pública no ejecuta este paquete); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos archivos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| runbare-qwen4-35b-a3b (este repo) | 35B totales / 3B activos | no disponible | EXL3 ~2,65 bits | Apache 2.0 | No ejecutable con runbare público |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Pesos originales | Apache 2.0 | Disponible en Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | EXL3 | Apache 2.0 | Disponible en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador (0,8 GB) | no disponible | DFlash | Apache 2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- El paquete no se puede ejecutar con la versión pública de runbare: requiere un motor no distribuido, según la propia model card.
- El formato EXL3 repacked no es cargable por backends estándar como llama.cpp, vLLM o TGI sin desarrollo adicional.
- Los datos del modelo base (idiomas, contexto, benchmarks, sesgos) no están documentados en esta ficha.
- La tabla N-gram de 20,8 GB exige espacio en disco y posible dependencia de E/S; su impacto real en latencia no está medido.
- El borrador de decodificación especulativa solo se emplea en Linux amd64, no en macOS.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en la documentación disponible.
- Aunque la licencia es Apache 2.0 (comercial permitida), las dependencias de empaquetado y el motor requerido pueden condicionar el uso en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tlpinney/runbare-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo borrador DFlash: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto runbare: https://runbare.dev
- Repositorio runbare: https://github.com/tlpinney/runbare
