# zelusmeetai/Qwen3.5-9B-Q4_0-GGUF

## Resumen

Qwen3.5-9B-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-9B, publicado por el usuario zelusmeetai. Se trata de una conversion "pura" a Q4_0 de los pesos del modelo original de Qwen, pensada especificamente para dos escenarios: el backend Qualcomm Hexagon (NPU) de llama.cpp y una autoprueba de GPU que requieren pesos de bloque estrictamente en Q4_0. La mayoria de los GGUF publicados mezclan K-quants y Q4_1, lo que rompe la compatibilidad con ese backend, y esta publicacion cubre ese hueco.

El modelo subyacente, Qwen3.5-9B, cuenta con 8.953.803.264 parametros (aproximadamente 9B) y se distribuye bajo licencia Apache 2.0. Esta ficha describe la variante cuantizada: un unico fichero GGUF de 5.051.131.104 bytes (unos 5,1 GB), generado con `llama-quantize` a partir de una fuente Q8_0. No se dispone de informacion publicada sobre arquitectura interna, contexto o datos de entrenamiento del modelo base en la informacion proporcionada.

La relevancia de esta ficha es practica: permite ejecutar un modelo de ~9B en hardware de consumo y en aceleradores NPU con un formato de pesos homogeneo, algo que no ofrecen las cuantizaciones hibridas habituales. Es un artefacto de despliegue, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; familia transformer segun nomenclatura Qwen, sin confirmar en la informacion) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (todos los pesos de bloque en Q4_0); fuente Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen3.5-9B-Q4_0.gguf`) |

Datos adicionales: tamano del repo 5,1 GB; SHA-256 del fichero `cd69d40ed649d80c1d37b55cfd57680fc7bba5e1816d8bd1dd5048714ed63486`; herramienta `llama-quantize` de llama.cpp release b12774; comando `llama-quantize --allow-requantize --pure Qwen3.5-9B-Q8_0.gguf Qwen3.5-9B-Q4_0.gguf Q4_0`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base Qwen3.5-9B en la informacion proporcionada. La model card de esta variante solo documenta el proceso de cuantizacion.

El proceso de generacion del fichero esta documentado con precision: se parte del GGUF Q8_0 publicado por unsloth (commit `3885219b6810b007914f3a7950a8d1b469d598a5`, SHA-256 `809626574d0cb43d4becfa56169980da2bb448f2299270f7be443cb89d0a6ae4`), se re-cuantiza con `llama-quantize` usando las opciones `--allow-requantize` y `--pure`, y se obtiene un unico fichero con todos los pesos de bloque en Q4_0. La etiqueta `imatrix` en los metadatos sugiere el uso de una matriz de importancia en el proceso, aunque la model card no lo detalla. Esta homogeneidad es la innovacion tecnica principal: garantiza compatibilidad con el backend Hexagon (NPU) de llama.cpp y con autopruebas de GPU que rechazan bloques K-quant o Q4_1.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-9B, sin detalle especifico en la informacion disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs tipo OpenAI, aunque no se especifica el alcance.
- Ejecucion en dispositivo: disenado para on-device (tag `on-device`), incluyendo aceleracion NPU via backend Hexagon de llama.cpp.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue en NPU Qualcomm: el formato Q4_0 puro permite ejecutar el modelo en el backend Hexagon de llama.cpp, algo imposible con GGUFs hibridos. Adecuado para dispositivos con Snapdragon y aceleracion NPU.
- Inferencia en portatiles y equipos de consumo: con 5,1 GB en disco y pesos Q4_0, el modelo cabe en GPUs de consumo con 6-8 GB de VRAM, permitiendo asistentes locales sin conexion.
- Autopruebas de GPU y validacion de hardware: el fichero sirve como referencia estable para tests de rendimiento en GPU que exigen bloques Q4_0 homogeneos.
- Asistente conversacional local: el tag `conversational` y el tamano contenido lo hacen apto para chatbots de escritorio con llama.cpp u Ollama, con privacidad total de datos.
- Prototipado rapido de aplicaciones LLM: al ser un unico fichero GGUF de 5 GB, se integra facilmente en pipelines de prueba con llama.cpp y servidores compatibles con endpoints.
- Evaluacion comparativa de cuantizaciones: permite medir la degradacion de calidad de Q4_0 puro frente a Q8_0 o K-quants sobre el mismo modelo base, util para decidir el formato de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,1 GB solo para pesos; con overhead de contexto y cache KV, entre 6 y 7 GB para contextos moderados (estimacion, no dato publicado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100, H100 y L40S. En GPUs de 6-8 GB (RTX 2060, RTX 3050) puede caber con contexto reducido.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM; con 8 GB hay margen para contexto amplio.
- NPU: compatible con el backend Qualcomm Hexagon de llama.cpp (motivo principal de esta cuantizacion).
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), Ollama, servidores compatibles con endpoints OpenAI; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3.5-9B-Q4_0-GGUF | ~9B | no disponible | GGUF Q4_0 puro | Apache 2.0 | Objetivo: NPU Hexagon y tests de GPU |
| unsloth/Qwen3.5-9B-GGUF | ~9B | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Fuente del Q8_0 usado; mezcla K-quants |
| Qwen/Qwen3.5-9B | ~9B | no disponible | safetensors | Apache 2.0 | Modelo base original |

La diferencia clave frente a las alternativas es la pureza del formato Q4_0, no el rendimiento del modelo, que es identico al base salvo la perdida propia de la cuantizacion a 4 bits.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: Q4_0 es una cuantizacion agresiva de 4 bits; se espera degradacion en tareas de razonamiento y codigo frente al modelo en BF16 o Q8_0, aunque no hay mediciones publicadas.
- Sin datos de evaluacion: no hay benchmarks que cuantifiquen la degradacion real de esta variante.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica para esta cuantizacion.
- Idiomas y contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia del modelo original; verificar los terminos del modelo base Qwen3.5-9B.
- Madurez: el repositorio tiene 0 descargas y 0 likes; es una publicacion reciente y sin validacion comunitaria, por lo que conviene verificar el SHA-256 antes de usarlo en produccion.
- Compatibilidad limitada: al ser Q4_0 puro, puede rendir peor que K-quants en GPUs convencionales, donde los formatos K-quant suelen ofrecer mejor relacion calidad/tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Qwen3.5-9B-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente del Q8_0: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (herramienta de cuantizacion y backend Hexagon): https://github.com/ggml-org/llama.cpp
