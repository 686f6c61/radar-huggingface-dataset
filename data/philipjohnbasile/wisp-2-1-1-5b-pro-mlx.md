# philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX

## Resumen

Wisp-2.1-1.5B-Pro-MLX es una cuantizacion en 8 bits para MLX del modelo Wisp-2.1-1.5B-Pro, desarrollado por philipjohnbasile como parte de la familia Wisp Fieldbook. Se trata de un modelo de 1.543.714.304 parametros construido sobre la arquitectura Qwen2 y destilado a partir de un profesor de 32B, especializado en completado de codigo en el editor mediante tareas de fill-in-the-middle (FIM). Su proposito no es la generacion conversacional general, sino la autocompletacion de baja latencia integrada en el flujo de escritura del desarrollador.

La relevancia de esta variante concreta reside en dos decisiones tecnicas: la cuantizacion 8-bit para Apple Silicon (pesos de 1,64 GB descargables) y la incorporacion de decodificacion especulativa EAGLE-3 v2, que permite alcanzar una latencia p50 de 30,41 ms por pulsacion en un M5 Max. Esto lo situa en el rango de viabilidad para autocompletado interactivo en portatiles, no solo en servidores.

El modelo declara licencia Apache 2.0 y se distribuye unicamente en formato MLX (safetensors), por lo que su uso esta restringido al ecosistema de Apple Silicon. Los pesos BF16 originales estan disponibles en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (destilado de profesor 32B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); pesos BF16 en el modelo base |
| Idiomas soportados | codigo (11 lenguajes en el conjunto de evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,64 GB de descarga |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 con aproximadamente 1,5B de parametros, obtenido por destilacion de un profesor de 32B segun indica la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La tarea central de entrenamiento es fill-in-the-middle, con soporte para los ordenes PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).

La innovacion tecnica destacable es la integracion de decodificacion especulativa EAGLE-3 v2 en la version MLX, descrita por el autor como lossless. Esta tecnica emplea un modelo borrador ligero para proponer tokens que el modelo principal verifica en paralelo, reduciendo la latencia por token sin alterar la distribucion de salida. El resultado declarado es una latencia p50 de 30,41 ms por pulsacion en caliente sobre un Apple M5 Max.

## Capacidades

- Completado de codigo fill-in-the-middle (FIM) en orden PSM y SPM.
- Autocompletado en el editor con contexto de repositorio.
- Generacion de texto y modo conversacional (pipeline text-generation).
- Cobertura de codigo en 11 lenguajes segun el conjunto de evaluacion Tier-1.
- Decodificacion especulativa EAGLE-3 v2 para baja latencia.
- Cuantizacion 8-bit optimizada para Apple Silicon via MLX.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues naturales: no disponible (el campo de idioma declara solo "code").
- Vision o audio: no disponible.

## Casos de uso

- Autocompletado en IDE sobre macOS: el modelo se integra como motor de sugerencias inline en editores nativos de Apple Silicon, con latencia de 30 ms que evita interrumpir el flujo de escritura.
- Relleno de funciones incompletas: dado un prefijo y un sufijo de codigo, el modelo genera el cuerpo intermedio mediante FIM, util para completar stubs y firmas de funciones ya definidas.
- Asistentes de refactorizacion locales: al ejecutarse en el dispositivo sin conexion, permite sugerir cambios de codigo en repositorios con requisitos de privacidad o sin acceso a red.
- Generacion de tests a partir de contexto de repositorio: el modelo usa contexto de repositorio en la evaluacion Tier-1, por lo que puede emplearse para proponer casos de prueba coherentes con el codigo circundante.
- Prototipado rapido en portatiles: con 1,64 GB de pesos cabe en equipos con memoria unificada modesta, lo que facilita entornos de desarrollo sin GPU dedicada.
- Integracion en pipelines de documentacion de codigo: puede generar fragmentos de ejemplo y snippets para documentacion tecnica a partir de firmas y contexto.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como banco de pruebas para medir el impacto de EAGLE-3 en latencia sobre hardware Apple.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Conjunto | Resultado |
|---|---|---|
| Exact Match (PSM/SPM mixto, MLX-8bit) | Wisp Blind Tier-1 Repo-Context FIM (n=566, 30 repos, 11 lenguajes) | 37,99 % |
| Exact Match (SPM warm-cache) | Wisp Blind Tier-1 Repo-Context FIM | 40,64 % |
| pass@1 ejecutable | Tier-2A (n=80, 8 lenguajes) | 90,0 % |
| pass@1 repositorio real | Tier-2B (n=240, 8 lenguajes) | 12,5 % |
| Latencia p50 por pulsacion en caliente | M5 Max, EAGLE-3 v2, MLX | 30,41 ms |

La diferencia entre el pass@1 de Tier-2A (90,0 %) y Tier-2B (12,5 %) sugiere que el modelo rinde bien en tareas controladas pero encuentra dificultades notables en repositorios reales, un dato relevante para calibrar expectativas en produccion.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos 8-bit ocupan 1,64 GB; con overhead de runtime MLX se estima un consumo en torno a 2-3 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: Apple Silicon con soporte MLX (series M1 a M5); el benchmark de latencia se realizo en un M5 Max.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon y memoria unificada suficiente; no es compatible con CUDA ni con GPUs NVIDIA.
- Opciones de despliegue: MLX (libreria nativa), con soporte de decodificacion especulativa EAGLE-3 v2. vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato segun la informacion disponible.
- Latencia: 30,41 ms p50 por pulsacion en caliente en M5 Max con EAGLE-3 v2.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-MLX | 1,54B | no disponible | FIM para editor, MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Wisp-2.1-1.5B-Pro | 1,54B | no disponible | FIM para editor, BF16 | Apache 2.0 | Hugging Face |
| Alternativas de completado de codigo de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El modelo esta especializado en codigo; su competencia en lenguaje natural general no esta documentada y el campo de idioma declara unicamente "code".
- El pass@1 en repositorios reales (Tier-2B) es del 12,5 %, muy inferior al 90,0 % en tareas controladas, lo que indica fragilidad ante contextos reales.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La exact match en FIM ronda el 38-40 %, por lo que una parte mayoritaria de las sugerencias no coincidira exactamente con la referencia.
- Compatibilidad limitada a Apple Silicon y MLX; no funciona en CUDA, ROCm ni en GPUs NVIDIA.
- La longitud de contexto no esta publicada, lo que dificulta planificar su uso con repositorios grandes.
- Riesgo de alucinacion en APIs y funciones inexistentes, habitual en modelos de completado de codigo pequenos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo destilado conviene revisar las condiciones del modelo profesor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Demo/playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
