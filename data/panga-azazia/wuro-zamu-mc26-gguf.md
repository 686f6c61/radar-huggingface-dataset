# Panga-Azazia/Wuro-Zamu-mc26-GGUF

## Resumen

Wuro-Zamu-mc26-GGUF es un modelo de lenguaje multimodal (vision-language) publicado por el usuario Panga-Azazia en Hugging Face, distribuido en formato GGUF para su uso con llama.cpp. La nomenclatura del repositorio y las etiquetas asociadas (lfm3_audio, vision-language-model, conversational) indican que se trata de una variante derivada de la familia LFM3 con capacidades de audio y vision, cuantizada y empaquetada para inferencia local. El modelo cuenta con aproximadamente 1.728 millones de parametros totales y un tamano de repositorio de 5,8 GB.

Su relevancia practica radica en que permite ejecutar un modelo multimodal conversacional en hardware de consumo mediante llama.cpp, sin necesidad de GPU de datacenter. No obstante, la informacion publica disponible es muy limitada: no se especifican licencia, idiomas soportados, arquitectura exacta ni resultados de benchmarks, y el repositorio esta restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo.

Este tipo de publicaciones refleja una tendencia creciente: la cuantizacion de modelos multimodales pequenos (en el rango de 1-2 mil millones de parametros) para despliegue en local, orientados a tareas conversacionales con entrada de imagen y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta lfm3_audio sugiere base LFM3 con modulo de audio; no confirmado) |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (inferencia via llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo. Las etiquetas del repositorio indican que es un modelo vision-language con componente de audio (lfm3_audio) y que emplea codigo personalizado (custom_code), lo que sugiere una implementacion que requiere archivos de codigo adicionales mas alla de los pesos GGUF estandar. El tag "unsloth" apunta a que el ajuste o la generacion de la cuantizacion se realizo con herramientas de Unsloth, aunque no se detalla el proceso.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco se especifica si el modelo es una cuantizacion directa de un modelo base de la familia LFM3 o un ajuste fino adicional sobre ella.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Procesamiento de vision: el repositorio se etiqueta como vision-language-model, por lo que se espera soporte de entrada de imagen.
- Procesamiento de audio: la etiqueta lfm3_audio indica soporte de entrada o salida de audio (no se detalla si es entrada, salida o ambas).
- Compatibilidad con llama.cpp y endpoints compatibles (tags llama.cpp, llama-cpp, endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local con entrada de audio: el modelo puede integrarse en aplicaciones de escritorio o moviles que transcriban o procesen voz del usuario mediante llama.cpp, aprovechando su tamano reducido (~1,7 mil millones de parametros) para ejecutarse en CPU o GPU de consumo.
- Analisis de imagenes en local: al ser un vision-language model, puede usarse para descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados sin enviar datos a la nube.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran experimentar con pipelines de vision y audio en un entorno controlado pueden desplegarlo con llama.cpp y evaluar su comportamiento antes de comprometerse con modelos mayores.
- Integracion en entornos con restricciones de privacidad: al ejecutarse localmente, es adecuado para escenarios donde no se permite enviar audio o imagenes a servicios externos (sanidad, legal, entornos industriales).
- Educacion e investigacion: util como objeto de estudio para analizar el comportamiento de modelos multimodales pequenos cuantizados en GGUF, comparando precision y latencia frente a sus versiones sin cuantizar.
- Generacion de respuestas conversacionales en dispositivos de borde: su tamano permite desplegarlo en Raspberry Pi, mini-PC o portatiles sin GPU dedicada mediante llama.cpp, para prototipos de asistentes de voz o chat con imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,73 mil millones de parametros, una cuantizacion Q4 de 4 bits ocuparia aproximadamente 1 GB de pesos, mas overhead de contexto y del modulo multimodal (vision/audio), que puede anadir entre 0,5 y 1,5 GB adicionales segun la implementacion. El repositorio completo pesa 5,8 GB, lo que sugiere que incluye multiples cuantizaciones o componentes adicionales.
- GPU recomendadas: no hay datos especificos del autor. Por tamano, el modelo es apto para GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y superiores; tambien cabe en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM para cuantizaciones bajas, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y potencialmente servidores compatibles con la API de llama.cpp; no se confirma soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks publicados ni especificaciones confirmadas de arquitectura, contexto o licencia. Como referencia cualitativa, el modelo se situa en la categoria de modelos multimodales pequenos cuantizados en GGUF, donde existen alternativas como:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wuro-Zamu-mc26-GGUF | ~1,73 mil millones | No disponible | No disponible | Gated en Hugging Face |
| LFM3 (familia base) | No disponible | No disponible | No disponible | No confirmado en esta ficha |
| Otros VLM pequenos en GGUF | Variable | Variable | Variable | Publicos en Hugging Face |

No se incluyen cifras de rendimiento comparativo porque no hay benchmarks disponibles para este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no haber model card detallada, no se documentan sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado; los modelos de ~1,7 mil millones de parametros suelen presentar mayor tasa de alucinacion que modelos de mayor escala, especialmente en tareas de razonamiento y conocimiento factual.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- Restricciones de licencia para uso comercial: la licencia no esta especificada y el acceso es restringido (gated), por lo que no puede asumirse uso comercial sin verificar las condiciones en Hugging Face.
- Caveat importante para produccion: el repositorio requiere codigo personalizado (custom_code) y acceso gated; la ausencia de benchmarks, model card y licencia clara lo hace inadecuado para produccion sin una evaluacion previa exhaustiva.
- El numero de descargas (21) y likes (0) indica un modelo muy reciente o poco adoptado, sin validacion comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Panga-Azazia/Wuro-Zamu-mc26-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
