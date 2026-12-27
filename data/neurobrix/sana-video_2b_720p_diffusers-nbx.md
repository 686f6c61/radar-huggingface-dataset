# Neurobrix/SANA-Video_2B_720p_diffusers-nbx

## Resumen
SANA-Video_2B_720p_diffusers-nbx es una adaptación de inferencia local del modelo de generación de vídeo texto-a-vídeo SANA-Video_2B_720p_diffusers, desarrollado por Neurobrix y derivado del modelo base de Efficient-Large-Model. Resuelve la conversión de pesos del formato original de difusión a un runtime propietario basado en Triton, orientado a ejecutar la generación de vídeo en hardware local sin depender de servicios en la nube. Con 2B parámetros y resolución nominal de 720p, ocupa un nicho de vídeo texto-a-vídeo relativamente ligero frente a modelos de mayor tamaño como Wan2.1 14B o HunyuanVideo. Es relevante porque la inferencia de modelos de vídeo sigue siendo intensiva en memoria, y esta librería de terceros (neurobrix) ofrece una alternativa de ejecución con soporte Triton que puede acelerar la adopción local. El acceso está restringido (gated) en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-vídeo (derivada de SANA-Video); detalles concretos no disponibles |
| Parámetros totales | 2B (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, sin contexto autoregresivo de texto) |
| Tipos de cuantización | No disponibles en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado; repo de 18,4 GB, librería neurobrix (no se detalla si safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento
El modelo base es SANA-Video_2B_720p_diffusers de Efficient-Large-Model, un modelo de difusión para texto-a-vídeo. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, por lo que esos datos quedan como no disponibles. La variante "-nbx" es un fine-tune/adaptación de Neurobrix cuyo cambio principal es la integración con su propio runtime basado en Triton (librería `neurobrix`) para inferencia local. No se especifican innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni esquemas híbridos en la información facilitada.

## Capacidades
- Generación de vídeo a partir de texto (pipeline text-to-video), con resolución nominal de 720p.
- Ejecución local mediante runtime Triton (librería neurobrix).
- No se dispone de confirmación sobre soporte de imagen-a-vídeo, vídeo-a-vídeo, control de cámara, tool calling, agentes, capacidades multilingües específicas ni modos de razonamiento.

## Casos de uso
- Prototipado de generación de vídeo en estaciones de trabajo locales: el modelo de 2B parámetros permite generar clips a 720p sin depender de APIs de pago, útil para equipos que necesitan iterar rápidamente sobre prompts de vídeo.
- Investigación en difusión de vídeo: permite reproducir experimentos sobre la arquitectura SANA-Video con pesos conocidos y runtime Triton, facilitando estudios comparativos controlados.
- Generación de material de storyboard y previsualización: para productoras y equipos de diseño que necesitan clips cortos de referencia antes de rodar o animar.
- Integración en pipelines de creación de contenido automatizado: mediante la librería neurobrix, se puede orquestar la generación de vídeo dentro de flujos de producción de contenido para redes sociales o publicidad.
- Pruebas de runtime Triton: útil para desarrolladores que quieren evaluar el rendimiento de kernels Triton aplicados a modelos de difusión de vídeo en su propio hardware.
- Escenarios con requisitos de privacidad de datos: al ejecutarse localmente, los prompts y el material generado no salen de la infraestructura del usuario, adecuado para sectores con restricciones de confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, el repositorio ocupa 18,4 GB, lo que sugiere requisitos de memoria elevados para la inferencia a 720p; la VRAM concreta dependerá del runtime y de la cuantización, no detallados.
- GPU recomendadas: no disponible. El uso de Triton apunta a GPUs NVIDIA (A100, H100, RTX 4090, etc.), pero la información no confirma la lista de hardware soportado.
- Cabe en GPU consumer: no confirmado; el tamaño de 18,4 GB del repo sugiere que un modelo de esta magnitud a 720p podría requerir GPUs de gama alta para memoria, pero no se confirma disponibilidad en GPUs consumer concretas.
- Opciones de despliegue: inferencia local mediante la librería neurobrix con backend Triton; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a LLM, no a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos cuantitativos de rendimiento en la información proporcionada. A continuación se comparan características disponibles de alternativas conocidas en la categoría de vídeo texto-a-vídeo:

| Modelo | Parámetros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| SANA-Video_2B_720p_diffusers-nbx (este modelo) | 2B | Apache-2.0 | Gated en HF; runtime neurobrix/Triton | Derivado del base de Efficient-Large-Model |
| Wan2.1 (Alibaba) | ~1.3B / 14B según variante (dato no confirmado en fuente) | Apache-2.0 (en variantes conocidas) | Pública en HF | Modelo popular de vídeo texto-a-vídeo; datos no verificados en esta búsqueda |
| HunyuanVideo | No disponible | No disponible | No disponible | Alternativa conocida del ecosistema; datos no disponibles para esta comparación |
| Open-Sora | No disponible | No disponible | No disponible | Proyecto abierto de generación de vídeo; datos no disponibles |

Los datos de parámetros, licencia y disponibilidad de los modelos comparados no proceden de la búsqueda web de esta ficha y deben verificarse antes de usarse en decisiones técnicas.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que puede complicar la automatización de pipelines.
- Licencia: el modelo base y este derivado declaran Apache-2.0, lo que en principio permite uso comercial, pero conviene revisar las condiciones específicas de acceso gated y verificar la licencia exacta de los componentes de SANA-Video.
- Idiomas soportados no disponibles: no se puede asegurar un buen rendimiento con prompts en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación y artefactos visuales: no hay datos de calidad publicados; los modelos de difusión de vídeo de 2B pueden presentar movimientos incoherentes o artefactos en escenas complejas.
- Runtime propietario (neurobrix): la librería no es estándar (diffusers, ComfyUI, etc.), lo que puede limitar la portabilidad y la comunidad de soporte.
- Datos de entrenamiento y sesgos no especificados: imposible evaluar sesgos conocidos a partir de la información disponible.
- Requisitos de hardware no confirmados: el tamaño del repositorio (18,4 GB) sugiere necesidades de memoria altas; validar antes de planificar despliegues en hardware consumer.

## Enlaces
- Modelo en Hugging Face (gated): https://huggingface.co/Neurobrix/SANA-Video_2B_720p_diffusers-nbx
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_720p_diffusers
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
