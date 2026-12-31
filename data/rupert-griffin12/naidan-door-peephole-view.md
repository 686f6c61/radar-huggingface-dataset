# Rupert-Griffin12/Naidan-Door-Peephole-View

## Resumen

Naidan-Door-Peephole-View es un LoRA de difusión para generación de imágenes de texto a imagen, publicado por Rupert-Griffin12 (colección artística "Naidan") y pensado para reproducir la estética de una vista a través de un visor de puerta electrónico: gran angular tipo ojo de pez en posición elevada, visitante en el centro mirando hacia arriba, marcos de puerta curvados por la distorsión y grano digital en las zonas oscuras. No es un modelo base, sino un adaptador de bajo rango que se aplica sobre checkpoints concretos para fijar un encuadre y un estilo fotográfico muy específicos.

El repositorio distribuye dos variantes del mismo concepto: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas en formato safetensors de archivo único y con el disparador `doorpeepholeviewconcept`. El paquete completo ocupa 0,4 GB, lo que refleja que se trata de pesos de LoRA y no de un modelo completo. Se publica con licencia MITNC-1.0 y documentación bilingüe en chino e inglés.

Su relevancia es acotada pero clara: cubre un caso de uso de nicho (planos de vigilancia y portería, videoporteros, escenas de pasillo residencial) que los modelos generalistas resuelven de forma inconsistente, y lo hace con ajustes de muestreo muy agresivos en el caso de Krea 2 (8 pasos, CFG 1), lo que permite iterar rápido en flujos de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión de texto a imagen; no es un modelo base |
| Parametros totales | No disponible (pesos de LoRA: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusión) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors (presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | Chino (zh) e ingles (en) en las indicaciones de texto |
| Licencia | MITNC-1.0 (license: other); la sección 2 excluye a Anthropic y a las partes que define |
| Formato de pesos | safetensors de archivo único (librería diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atención y proyección de un modelo de difusión preentrenado. El repositorio no documenta la arquitectura del modelo base subyacente (difusión latente tipo UNet o DiT), ni el rango del LoRA, ni las capas objetivo. Tampoco se especifican el número de pasos de entrenamiento, el conjunto de datos, la resolución de entrenamiento ni si hubo refinamiento con preferencias. Toda esa información figura como no disponible.

La única información técnica operativa que aporta la model card son los ajustes de muestreo registrados en las imágenes de ejemplo publicadas: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 0,8, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,6, 50 pasos, CFG 3, sampler Euler con schedule simple. Ambas configuraciones estaban combinadas con otros LoRA adicionales en los ejemplos, por lo que no deben interpretarse como recetas aisladas.

La innovación es de carácter estético y de encuadre más que algorítmico: el LoRA codifica una geometría de cámara concreta (ojo de pez elevado, distorsión circular en los bordes, esquinas redondeadas oscuras, halo interior ligeramente coloreado, desenfoque suave en los bordes y grano digital en zonas de baja luminosidad), junto con el motivo del sujeto mirando hacia el objetivo.

## Capacidades

- Generación de imágenes de texto a imagen con un encuadre fijo de visor de puerta: visitante centrado, mirando hacia arriba, cabeza y hombros agrandados y piernas y zapatos reducidos por la perspectiva.
- Reproducción de artefactos de cámara: distorsión de ojo de pez de gran angular, abombamiento del marco de puerta más cercano, estiramiento de patrones del suelo, esquinas redondeadas negras y viñeteado interior.
- Coherencia de escenario en pasillos de apartamentos antiguos, rellanos residenciales y pasillos de residencias de estudiantes.
- Grano digital y textura de sensor en las áreas oscuras, orientado a una apariencia de videoportero o cámara electrónica.
- Indicaciones de texto en chino e inglés.
- Integración en ComfyUI y en otros flujos que carguen safetensors de archivo único con LoRA.
- Control de la fuerza del adaptador (los ejemplos usan 0,6 y 0,8 según el modelo base).

No se documentan capacidades de visión, audio, tool calling, agentes, razonamiento multietapa ni generación de vídeo.

## Casos de uso

- Prototipado de escenas de videoportero para medios y ficción: el LoRA fija el punto de vista del visor y la distorsión de la lente, de modo que el diseñador de producción obtiene planos coherentes sin describir la óptica en cada indicación.
- Diseño de storyboards de suspense o terror doméstico: el ángulo alto con el visitante mirando a cámara genera tensión narrativa de forma consistente entre planos, útil para previsualizar secuencias antes del rodaje.
- Ambientación de videojuegos y experiencias interactivas con perspectivas de vigilancia: sirve para generar texturas de puertas, pantallas de portero automático y material de interfaz dentro de una escena de interior.
- Ilustración editorial sobre seguridad doméstica o vida en edificios de apartamentos: la estética de pasillo antiguo y dormitorio encaja con reportajes sobre vivienda, comunidad de vecinos o vigilancia.
- Pruebas comparativas de checkpoints: al existir versiones para Krea 2 y MOSS Image, permite evaluar cómo dos modelos base distintos interpretan el mismo encuadre de cámara con el mismo disparador `doorpeepholeviewconcept`.
- Composición con otros LoRA: los ejemplos documentados combinan este adaptador con otros pesos, así que puede usarse como capa de encuadre mientras otro LoRA controla el estilo o el personaje.
- Exploración de prompts geométricos: útil como referencia para estudiar hasta qué punto un modelo de difusión obedece instrucciones sobre posición de cámara, distancia focal y distorsión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas FID, CLIP-score, evaluaciones humanas ni comparaciones cuantitativas con otros LoRA.

## Requisitos de hardware

- Los pesos del LoRA ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el repositorio completo suma 0,4 GB.
- La VRAM necesaria depende por completo del modelo base sobre el que se aplique, no del adaptador. No se especifica en la documentación disponible.
- No se indican GPU recomendadas; el checkpoint MOSS Image de ejemplo se ejecutó con 50 pasos y CFG 3, y el de Krea 2 con 8 pasos y CFG 1, lo que sugiere una carga de cómputo muy distinta entre ambas variantes.
- No se especifica si cabe en GPU de consumo; con los checkpoints citados (bf16) el requisito vendría marcado por el modelo base, dato no disponible.
- Opciones de despliegue: ComfyUI (etiqueta explícita en el repositorio) y cualquier cargador compatible con LoRA en formato safetensors de archivo único.
- Latencia y throughput: no disponibles. A modo de referencia cualitativa, la configuración de 8 pasos del ejemplo de Krea 2 implica un número de pasos de muestreo bajo frente a los 50 del ejemplo de MOSS Image.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Door-Peephole-View | LoRA de texto a imagen | No disponible (234,7 MB / 148,7 MB) | No aplica | Sin benchmarks publicados | MITNC-1.0 | Hugging Face + Civitai |
| Naidan-Ceiling-Fisheye-Cam | LoRA de texto a imagen (misma colección) | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |
| Naidan-Pinhole-Cam-View | LoRA de texto a imagen (misma colección) | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |
| Naidan-Mirror-and-CCTV | LoRA de texto a imagen (misma colección) | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |

Las alternativas más directas son los otros adaptadores de la misma serie de cámara y vigilancia del mismo autor; el punto de diferenciación es el encuadre concreto (ojo de pez elevado en visor de puerta) frente al techo, el pinhol, el espejo o el interior de vehículo. No se dispone de datos cuantitativos para comparar el rendimiento entre ellos.

## Limitaciones y advertencias

- La licencia MITNC-1.0 es una licencia personalizada: la sección 2 excluye a Anthropic y a las partes que en ella se definen, de modo que conviene leer el texto completo antes de un uso comercial o corporativo.
- La licencia solo cubre el material original del autor; los derechos de terceros y las licencias de los modelos base sobre los que se aplique el LoRA siguen vigentes y no se detallan aquí.
- El LoRA depende de checkpoints concretos (Krea 2 y MOSS Image): aplicarlo sobre otro modelo base probablemente degrade el resultado, y la documentación no indica compatibilidad con otras familias.
- Los ejemplos publicados se generaron con otros LoRA adicionales cargados simultáneamente, por lo que replicar exactamente ese aspecto requiere reproducir esa combinación, que no se detalla.
- La fuerza del adaptador recomendada varía según el modelo base (0,6 para MOSS Image, 0,8 para Krea 2); los valores fuera de ese rango no están documentados.
- Sesgos: no hay información sobre sesgos del adaptador ni sobre el conjunto de datos de entrenamiento; un LoRA de encuadre puede arrastrar sesgos de composición y de apariencia del sujeto heredados del modelo base.
- Riesgo de alucinación: en modelos de difusión se manifiesta como artefactos estructurales (manos, texto en puertas, proporciones) agravados por la distorsión de ojo de pez y por el muestreo de pocos pasos con CFG 1.
- Idiomas: solo se indica soporte de chino e inglés en las indicaciones; no hay evidencia de funcionamiento en castellano.
- Produce únicamente imágenes estáticas; no hay soporte de vídeo, audio ni entrada multimodal.
- El autor advierte que el disparador `doorpeepholeviewconcept` se extrajo de las indicaciones de las imágenes de ejemplo y es solo un punto de partida, sin garantía de resultado.
- Trazas de muestra: los ejemplos enlazan a Civitai y a un espacio estático propio del autor, no a un conjunto de validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (v3450169): https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View/resolve/main/doorpeepholeviewconcept_krea2--v3450169.safetensors?download=true
- Descarga MOSS Image (v3427972): https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View/resolve/main/doorpeepholeviewconcept--v3427972.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Subserie CCTV y visores: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-cctv
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3019310
- Versión Krea 2 en Civitai: https://civitai.com/models/3019310?modelVersionId=3450169
- Versión MOSS Image en Civitai: https://civitai.com/models/3019310?modelVersionId=3427972
- Listado original en Civitai: https://civitai.com/models/3019310
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam, https://huggingface.co/Rupert-Griffin12/Naidan-Car-Cabin-CCTV, https://huggingface.co/Rupert-Griffin12/Naidan-Pinhole-Cam-View, https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV, https://huggingface.co/Rupert-Griffin12/Naidan-Secret-Peek
