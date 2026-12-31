# ushah/OrbitAlign-InternVL3-8B-F100

## Resumen

OrbitAlign-InternVL3-8B-F100 es un adaptador LoRA (PEFT) publicado por el usuario ushah sobre el modelo base multimodal OpenGVLab/InternVL3-8B. Forma parte del trabajo titulado *When the Agent Turns: Correctness-Aware Multimodal Reasoning over Panoramic Yaw Orbits*, y corresponde al checkpoint `IV_F100_8B` evaluado en el benchmark YawOrbit-Bench. El adaptador no incluye pesos del modelo base: debe cargarse junto a InternVL3-8B y su procesador de imagen.

El modelo aborda el razonamiento espacial multimodal sobre panoramas, en concreto la inferencia de orientaciones (yaw) y la corrección de respuestas en tareas de razonamiento espacial con imágenes panorámicas. Es relevante porque propone un enfoque de ajuste específico (OrbitAlign) para agentes que deben razonar sobre rotaciones y vistas panorámicas, un dominio poco cubierto por los adaptadores multimodales genéricos. El repositorio ocupa 1,3 GB y contiene únicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre InternVL3-8B (modelo base multimodal imagen-texto) |
| Parametros totales | No disponible (solo se publican pesos del adaptador; el base es InternVL3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se remite a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OpenGVLab/InternVL3-8B, un modelo multimodal de tipo transformer imagen-texto de 8B parámetros. La revisión base fijada es `853e3a797a661694b1b8ece0cb72dc2b23e3dac9`. El autor publica el hash SHA-256 del peso del adaptador (`1962450fd2b15689c97f7f9b27732f3c79b4370b5036e83de842f292b0322955`) y un `checkpoint_manifest.json` con el hash de la configuración original para verificar la correspondencia con el checkpoint evaluado.

El entrenamiento se enmarca en el método OrbitAlign, orientado a razonamiento multimodal con conciencia de corrección sobre órbitas de yaw panorámicas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El adaptador se distribuye como pesos LoRA únicamente; el procesador de imagen y los pesos base deben cargarse por separado.

## Capacidades

- Razonamiento espacial multimodal sobre imágenes panorámicas, con foco en orientaciones yaw.
- Inferencia imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con conciencia de corrección (correctness-aware) según el título del trabajo asociado.
- Evaluación específica en el benchmark YawOrbit-Bench.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el trabajo menciona "Agent" en el título, pero no se detallan capacidades de agente.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Razonamiento espacial sobre panoramas: el adaptador ajusta InternVL3-8B para inferir orientaciones y relaciones espaciales en imágenes equirectangulares, útil en robótica o navegación con cámaras panorámicas.
- Evaluación reproducible de investigación: al fijar la revisión base y publicar hashes, permite reproducir los resultados del paper sobre YawOrbit-Bench con el prompt y el scorer del repositorio.
- Análisis de vistas 360 grados en inspección: para tareas donde un agente debe determinar hacia dónde mira o cómo rotar una vista panorámica.
- Prototipado de agentes multimodales con razonamiento de orientación: como componente de un pipeline que combine percepción panorámica y decisiones de giro.
- Investigación en ajuste LoRA multimodal: sirve como ejemplo reproducible de adaptador PEFT sobre InternVL3-8B con verificación de integridad de pesos.
- Benchmarking comparativo de razonamiento espacial: permite contrastar el efecto de OrbitAlign frente al modelo base sin adaptador en tareas de yaw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a YawOrbit-Bench y al repositorio OrbitAlign para scripts y puntuación, pero no se incluyen cifras en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre InternVL3-8B, los requisitos son los del modelo base de 8B más el adaptador (el repo del adaptador ocupa 1,3 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base InternVL3-8B y de la cuantización elegida.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrbitAlign-InternVL3-8B-F100 | Adaptador LoRA sobre 8B | No disponible | No disponible | No disponible | Hugging Face (ushah) |
| OpenGVLab/InternVL3-8B (base) | 8B | No disponible | No disponible | Según modelo base | Hugging Face |
| Otros adaptadores LoRA sobre InternVL3-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; la comparación relevante es frente al modelo base sin adaptador.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador multimodal, persiste el riesgo del modelo base.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la licencia del adaptador no está indicada; el autor remite a la licencia y términos del modelo base, que deben revisarse antes de uso comercial.
- Caveats para producción: es un adaptador de investigación con 0 descargas y 0 likes; requiere cargar el modelo base y el procesador de imagen por separado, fijar la revisión base exacta y usar el prompt y scorer del paper para reproducir resultados. No se garantiza soporte ni mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ushah/OrbitAlign-InternVL3-8B-F100
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B
- Dataset YawOrbit-Bench: https://huggingface.co/datasets/ushah/YawOrbit-Bench
- Repositorio OrbitAlign: https://github.com/Uzshah/OrbitAlign
