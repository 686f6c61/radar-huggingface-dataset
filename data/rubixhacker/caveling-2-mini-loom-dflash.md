# rubixhacker/caveling-2-mini-loom-dflash

## Resumen

Caveling 2 Mini Loom DFlash es un paquete de despliegue (no un modelo entrenado desde cero) publicado por el usuario rubixhacker en Hugging Face. Empaqueta los pesos del modelo Caveling 2 Mini (finetune del modelo base caveman-so/caveling-2-mini, con pesos Apache-2.0) en el formato Loom (hrx-loom 0.3.0), un runtime de inferencia orientado a hardware AMD. El paquete incorpora doble drafting especulativo: Inco DFlash2 para contextos por debajo de 49.152 tokens y DSpark para contextos superiores, con profundidad de draft de 7.

El objetivo del paquete es servir el modelo con contexto largo (hasta 262.144 tokens en el preset `chat`) sobre plataformas AMD Strix Halo, aprovechando decodificacion especulativa para reducir latencia. Es un paquete solo de texto: el proyector de vision del modelo original se ha eliminado. La relevancia es acotada: se trata de un artefacto de despliegue muy especifico de hardware, con cero descargas y sin model card convencional con especificaciones del modelo subyacente.

No se dispone de informacion sobre arquitectura interna, numero de parametros, composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada. La model card se centra exclusivamente en detalles de empaquetado, compatibilidad de kernels y limitaciones del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Caveling 2 Mini; el paquete es un runtime Loom, hrx-loom 0.3.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (preset `chat`, Strix Halo) |
| Tipos de cuantizacion | NVFP4 para pesos principales (archivo `Caveling-2-Mini-NVFP4-attnQ8.gguf`, con atencion Q8); drafters en Q8_0 |
| Idiomas soportados | no disponible (paquete solo de texto) |
| Licencia | pesos Apache-2.0 (segun la model card); licencia del paquete no especificada |
| Formato de pesos | GGUF (NVFP4 para el modelo principal, Q8_0 para los drafters) empaquetado en formato Loom |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente Caveling 2 Mini (transformer, MoE u otra). La model card menciona que el paquete incluye kernels de atencion flash2 y kernels GEMM agrupados para MoE, lo que sugiere que el modelo base incorpora capas de mezcla de expertos, aunque no se confirma de forma explicita ni se detalla su configuracion. Tampoco se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El paquete en si implementa decodificacion especulativa dual: Inco DFlash2 (`dflash2-inco-Q8_0.gguf`) se activa con contextos inferiores a 49.152 tokens y DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`) por encima de ese umbral, con profundidad de draft de 7. Los drafters son los archivos del modelo base para los que se construyeron los programas originales; la verificacion del drafting es exacta y la aceptacion sobre el finetune se mide en el momento de la cualificacion. Los pesos principales son el finetune Caveling, con geometria y plantilla identicas al archivo Unsloth UD-Q4_K_XL salvo el attention sink y las proyecciones dynamic-conv, que Caveling almacena en F32 en lugar de BF16; esos 32 tensores se anaden a la lista de conversion exacta F32 a BF16 de `weights.loom`, por lo que no hace falta reempaquetar el checkpoint.

## Capacidades

- Generacion de texto (el paquete es explicitamente solo de texto; el proyector de vision se ha eliminado).
- Soporte de tool calling segun la plantilla del modelo, con una limitacion conocida en la serializacion de argumentos (ver limitaciones).
- Razonamiento multi-turno con contexto largo de hasta 262.144 tokens en el preset `chat`.
- Decodificacion especulativa con dos drafters segun el tamano del contexto.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible en este paquete (vision eliminada).

## Casos de uso

- Despliegue de inferencia en hardware AMD Strix Halo: el paquete esta optimizado para esta plataforma con kernels adaptados, lo que permite servir el modelo en equipos con GPU integrada de AMD sin recurrir a CUDA.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir manuales, expedientes o bases de codigo extensas en una sola pasada, manteniendo coherencia entre secciones distantes.
- Asistentes conversacionales de sesion larga: el contexto amplio permite mantener historiales de conversacion extensos sin truncado agresivo, util en atencion al cliente o tutoria interactiva.
- Automatizacion de agentes con tool calling: el modelo puede invocar funciones y encadenar pasos, aunque los clientes deben enviar los argumentos como objeto JSON o unicode sin escapar para evitar el problema de serializacion descrito.
- Redaccion y resumen tecnico: generacion de resumenes de documentacion extensa o de transcripciones largas aprovechando la ventana de contexto.
- Prototipado e investigacion en hardware AMD: sirve como banco de pruebas para evaluar decodificacion especulativa y rendimiento de kernels en GPUs AMD antes de pasar a produccion.
- Analisis de codigo en repositorios medianos: la ventana de contexto permite cargar varios archivos y razonar sobre dependencias, siempre que el cliente gestione correctamente los argumentos de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; los pesos principales estan en NVFP4, lo que reduce el footprint frente a BF16, pero no se indica el tamano total del modelo ni el consumo medido.
- GPU compatibles: AMD Strix Halo (preset `chat`, contexto 262.144). La Radeon R9700 (gfx12) no es compatible todavia con este paquete: los kernels flash2 y los GEMM agrupados para MoE estan compilados para gfx11 y fallan la compilacion en gfx12 (`AMDGPU/023 vector.fragment.load`). En R9700 debe usarse el paquete modular sin drafting `rubixhacker/caveling-2-mini-loom`.
- GPU consumer: no se confirma compatibilidad con GPUs consumer NVIDIA; el paquete esta orientado a AMD.
- Opciones de despliegue: runtime Loom (hrx-loom 0.3.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; la decodificacion especulativa con profundidad 7 busca reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni especificaciones del modelo subyacente que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Paquete especifico de hardware: no funciona en Radeon R9700 (gfx12) por incompatibilidad de kernels; requiere Strix Halo u otra plataforma gfx11 compatible.
- Solo texto: el proyector de vision del modelo original se ha eliminado, por lo que no hay capacidades multimodales.
- Limitacion conocida de tool calling: los argumentos enviados por el cliente como cadena JSON con escapes unicode se renderizan en el historial conservando los escapes en lugar de canonicalizarse a unicode crudo; los clientes que envian objeto JSON o unicode sin escapar funcionan correctamente. La correccion depende del PR #3551 de hrx-system, no incluido en 0.3.0.
- Drafters del modelo base: los archivos de drafting son los del modelo base, no los propios de Caveling; la aceptacion sobre el finetune se mide en cualificacion y los GGUFs DSpark propios de Caveling quedan como sustitucion futura.
- Licencia: los pesos se declaran Apache-2.0, pero la licencia del paquete Loom y de los drafters no se especifica; conviene verificarla antes de uso comercial.
- Sin datos de sesgos, alucinacion ni rendimiento: la model card no aporta evaluaciones de calidad, por lo que no se puede valorar el riesgo de alucinacion ni el comportamiento multilingue.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rubixhacker/caveling-2-mini-loom-dflash
- Paquete modular sin drafting para R9700: https://huggingface.co/rubixhacker/caveling-2-mini-loom
- Modelo base citado en la model card: caveman-so/caveling-2-mini (referencia textual, sin URL directa en la informacion)
- Paquete de origen de los programas: loom-fun/unsloth-Inkling-2-Mini-loom (referencia textual, sin URL directa en la informacion)
- PR de correccion de tool calling: hrx-system PR #3551 (referencia textual, sin URL directa en la informacion)
