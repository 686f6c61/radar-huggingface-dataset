# rhinos0608/skyrimnet-d1-2b

## Resumen

SkyrimNet d1-2B es un adaptador LoRA experimental desarrollado por rhinos0608 sobre el modelo base LiquidAI/d1-2B, orientado a la adaptación de dominio para peticiones de decisión textuales en el contexto de SkyrimNet. No se trata de un modelo independiente ni fusionado: los pesos originales del modelo base no se redistribuyen y el adaptador debe cargarse sobre el motor de decisión nativo de d1.

El proyecto aborda un problema muy específico: la toma de decisiones estructuradas (decision slots con objetivos de probabilidad suave) en lugar de la generación autoregresiva de texto convencional. El adaptador se entrenó con 1.709 ejemplos de entrenamiento y 156 de validación, con LoRA de rango 16 y 8.798.208 parámetros entrenables, y muestra una mejora modesta pero medible en precisión sobre el modelo base en un conjunto OOD congelado (de 78,91% a 84,35% en el checkpoint de época 2).

Es relevante como ejemplo de adaptación paramétricamente eficiente (PEFT) a una tarea de decisión con API propia, aunque su alcance es acotado: el propio autor lo describe como una línea base de baja capacidad, sin evaluación de calibración ni de regresiones en dominio general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/d1-2B (arquitectura del modelo base no detallada en la información disponible) |
| Parámetros totales | No disponible (adaptador con 8.798.208 parámetros entrenables; totales del modelo base no disponibles) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (ejemplos de entrenamiento de 151 a 29.217 tokens, sin truncamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/d1-2B mediante LoRA con rango 16, alpha 32 y dropout 0,05, apuntando a los módulos o_proj, in_proj, out_proj y w2. El entrenamiento emplea slots de decisión nativos y objetivos de probabilidad suave, no SFT autoregresivo. Se usó precisión BF16, tasa de aprendizaje 6e-5, acumulación de gradientes 4 y semilla 140126. El plan contemplaba tres épocas; el artefacto publicado corresponde a la época 2 (856 pasos de optimizador).

El conjunto de datos consta de 1.709 ejemplos de entrenamiento y 156 de validación, con partición a nivel de petición y sin truncamiento (rango de 151 a 29.217 tokens). El autor indica que el dataset es privado y que los registros individuales del benchmark, el estado del optimizador y los registros brutos de entrenamiento se excluyen intencionadamente; solo se publican métricas agregadas y hashes de partición en metrics.json.

La carga requiere un entorno compatible con Transformers, PyTorch y PEFT, y copiar dos archivos de la carpeta compatibility/ sobre los archivos Python correspondientes del modelo base antes de cargar. Estos archivos contienen modificaciones de compatibilidad para Windows CUDA (SDPA fusionado con ahorro de memoria, máscaras de decisión exactas y compatibilidad del modelo). El autor advierte explícitamente de no sustituir la atención de decisión nativa por atención causal.

## Capacidades

- Toma de decisiones estructuradas mediante la API de decisión nativa de d1 (decision slots con salidas de probabilidad), no generación de texto libre.
- Adaptación de dominio a peticiones de decisión textuales de SkyrimNet.
- Procesamiento de entradas de contexto largo: los ejemplos de entrenamiento alcanzan hasta 29.217 tokens sin truncamiento.
- Soporte de carga como adaptador PEFT/LoRA sobre el modelo base con Transformers y PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Toma de decisiones en juegos y simulaciones basadas en texto: el adaptador puede integrarse en el motor de decisión de d1 para seleccionar acciones o respuestas estructuradas en peticiones de SkyrimNet, aprovechando los slots de decisión nativos en lugar de generar texto.
- Investigación en PEFT aplicado a tareas de decisión: sirve como línea base reproducible para estudiar el efecto de LoRA (rango, módulos objetivo) en modelos de decisión con objetivos de probabilidad suave, dado que el autor publica la receta y el código de entrenamiento.
- Experimentación con contextos muy largos en decisión: al entrenarse sin truncamiento con entradas de hasta 29.217 tokens, es útil para probar cómo se comporta un adaptador LoRA cuando la petición incluye historial extenso.
- Prototipado de mods o agentes para SkyrimNet: un desarrollador puede cargar el adaptador sobre el modelo base local y evaluar si mejora las decisiones respecto al base antes de invertir en un ajuste propio.
- Estudio de compatibilidad de código personalizado: el repositorio incluye parches de compatibilidad para Windows CUDA y máscaras de decisión exactas, útiles como referencia para quien necesite ejecutar d1 en ese entorno.
- Evaluación comparativa de checkpoints: los checkpoints de época 1 y 2 permiten analizar la evolución de precisión y entropía cruzada de validación (de 1,4357 a 1,4061) en un conjunto OOD congelado.

## Benchmarks y rendimiento

Evaluación sobre conjunto OOD congelado de 154 peticiones y 294 decisiones (backend fusionado):

| Checkpoint | Precisión | Precisión macro por familia | Entropía cruzada de validación |
|---|---:|---:|---:|
| Base | 78,91% | 81,51% | no medida |
| Época 1 | 82,99% | 84,17% | 1,4357 |
| Época 2 | 84,35% | 84,25% | 1,4061 |

El autor señala que el cambio de backend afectó ligeramente a las predicciones del base, por lo que la tabla usa la línea base fusionada. El benchmark es específico del proyecto y no establece superioridad general en tareas de decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base LiquidAI/d1-2B y de la precisión usada; el entrenamiento se realizó en BF16 sobre CUDA).
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en un entorno Windows CUDA con SDPA fusionado y ahorro de memoria.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante Transformers, PyTorch y PEFT con trust_remote_code y código personalizado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyrimNet d1-2B (adaptador) | 8.798.208 entrenables (LoRA) sobre d1-2B | No disponible (entradas de hasta 29.217 tokens en entrenamiento) | 84,35% precisión en benchmark propio OOD (294 decisiones) | LFM Open License v1.0 | Hugging Face (adaptador) |
| LiquidAI/d1-2B (base) | No disponible | No disponible | 78,91% precisión en el mismo benchmark | LFM Open License v1.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar el modelo base LiquidAI/d1-2B y aplicar los parches de la carpeta compatibility/ antes de cargar.
- El autor lo describe como una línea base de baja capacidad, no como una configuración optimizada; no se ha establecido la sensibilidad a módulos ni a rango.
- No se han evaluado la calibración, las capacidades generales ni las regresiones en dominio general.
- El benchmark es específico del proyecto (154 peticiones, 294 decisiones) y no demuestra superioridad general en tareas de decisión.
- La ruta de carga remota empaquetada no ha pasado una prueba de humo de inferencia de extremo a extremo; se recomienda revisar el código personalizado antes de habilitar trust_remote_code.
- El dataset es privado y no se publican registros individuales del benchmark, estado del optimizador ni registros brutos de entrenamiento, lo que limita la reproducibilidad completa.
- Licencia LFM Open License v1.0: deben revisarse las restricciones de uso comercial del modelo base y de los archivos modificados.
- No es una publicación oficial de Liquid AI; es un proyecto independiente.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Soporte de idiomas: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rhinos0608/skyrimnet-d1-2b
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Código de entrenamiento: https://github.com/rhinos0608/skyrimnet-d1-2b
- Licencia: LICENSE (incluida en el repositorio de Hugging Face)
