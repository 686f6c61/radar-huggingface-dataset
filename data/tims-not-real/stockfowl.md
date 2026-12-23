# tims-not-real/stockfowl

## Resumen

Stockfowl es un modelo de generacion de texto de tipo GPT-2 publicado por el usuario `tims-not-real` en Hugging Face y etiquetado como "fighter" dentro del ecosistema Cockpit (`cockpit-fighter`, clase `bantam-text`), un entorno de evaluacion de agentes y modelos alojado en el repositorio `cockpit-gym`. Segun la propia model card, no ha sido entrenado: todos sus pesos estan fijados manualmente, lo que lo convierte en un artefacto de referencia o de pruebas mas que en un modelo de proposito general.

Con 61.383.536 parametros (aproximadamente 61,4 millones) y un repo de 0,5 GB, su tamano encaja con la arquitectura GPT-2 clasica en su variante pequena/media. Su relevancia es acotada: sirve como pieza de test en pipelines de evaluacion, como baseline reproducible sin coste de entrenamiento y como ejemplo de integracion con `transformers` y con text-generation-inference.

La informacion publicada es minima: no hay datos de entrenamiento, idiomas declarados, benchmarks ni documentacion tecnica adicional. Esta ficha refleja unicamente lo disponible y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, segun tag `gpt2`) |
| Parametros totales | 61.383.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; GPT-2 estandar usa 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card indica que Stockfowl es un "Cockpit fighter" de clase `bantam-text`, con la etiqueta `gpt2` en el Hub, lo que apunta a una arquitectura transformer decoder-only de la familia GPT-2. No se documenta numero de capas, dimensiones de embedding, cabezas de atencion ni mecanismos adicionales (RoPE, atencion lineal, MoE, SSM, etc.).

El dato mas relevante es que el autor declara explicitamente que **no ha habido entrenamiento**: todos los pesos estan fijados a mano. Esto implica que no existen datos de entrenamiento, corpus, tokens procesados, ni fases de RLHF, DPO o instruccion. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o modos de razonamiento. El modelo debe tratarse como un artefacto sintetico de pesos manuales, no como un modelo entrenado con datos reales.

## Capacidades

- Generacion de texto autoregresiva basica, segun el pipeline declarado (`text-generation`).
- Integracion con la libreria `transformers` y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Compatibilidad con el entorno Cockpit como "fighter" de clase `bantam-text` para pruebas y evaluaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Pruebas de integracion de pipelines `transformers`: el modelo puede cargarse como cualquier GPT-2 para validar que un entorno de inferencia (carga de safetensors, tokenizer, generacion) funciona de extremo a extremo sin depender de un modelo grande.
- Evaluacion de agentes en Cockpit: al estar registrado como `cockpit-fighter` de clase `bantam-text`, se usa como contendiente de referencia en torneos o benchmarks del entorno `cockpit-gym`.
- Baseline reproducible sin coste de entrenamiento: al tener pesos fijados manualmente, cualquier resultado obtenido con el es reproducible sin depender de datos de entrenamiento ni de semillas.
- Pruebas de carga y latencia en infraestructura: con ~61,4 M de parametros y 0,5 GB de repo, sirve para medir throughput y latencia de un endpoint TGI o de un servidor `transformers` antes de desplegar modelos mayores.
- Docencia y demostraciones de arquitectura GPT-2: permite inspeccionar pesos y activaciones en un modelo pequeno sin las restricciones de licencia o acceso de los modelos comerciales.
- Tests de regresion en CI: puede incluirse en suites automatizadas que comprueben que una actualizacion de libreria no rompe la carga de pesos safetensors ni la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,25 GB solo de pesos (61,4 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU.
- VRAM estimada en FP16/BF16: aproximadamente 0,12 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles; por tamano, la generacion en GPU consumer deberia ser de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stockfowl | 61,4 M | no disponible | Apache 2.0 | Hugging Face (`tims-not-real/stockfowl`) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face (`openai-community/gpt2`) |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Hugging Face (`openai-community/gpt2-medium`) |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face (`distilbert/distilgpt2`) |

Stockfowl es mas pequeno que GPT-2 small y que DistilGPT-2, pero a diferencia de ellos no ha sido entrenado con corpus de texto, por lo que su calidad generativa no es comparable. Su ventaja es la licencia Apache 2.0 y su rol especifico como fighter de Cockpit.

## Limitaciones y advertencias

- Al no haber entrenamiento, la calidad de generacion de texto es impredecible y no apta para produccion.
- Sesgos conocidos: no disponibles; al no haber datos de entrenamiento, no se pueden caracterizar sesgos de corpus.
- Riesgo de alucinacion: alto en el sentido de que la salida no esta anclada a datos aprendidos; no debe usarse para tareas factuales.
- Limitaciones de contexto o idioma: no declaradas; el contexto no esta documentado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad.
- Caveat para produccion: no usar como modelo de servicio al cliente ni en pipelines que dependan de coherencia semantica; su proposito es experimental y de evaluacion.
- La fecha de creacion (2026-12-20) y el autor `tims-not-real` sugieren un artefacto de prueba, no un modelo mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/tims-not-real/stockfowl
- Repositorio Cockpit Gym: https://github.com/ruggsea/cockpit-gym
