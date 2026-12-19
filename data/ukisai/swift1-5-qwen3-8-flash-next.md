# ukisai/Swift1.5-Qwen3.8-Flash-Next

## Resumen

Swift 1.5 Qwen3.8-Flash-Next es un derivado de Qwen/Qwen3.8-Flash-Next desarrollado por UkisAI mediante post-entrenamiento orientado a la eficiencia del razonamiento. El modelo mantiene la arquitectura Mixture-of-Experts (MoE) del modelo base y sus capacidades multimodales (pipeline image-text-to-text), pero reduce el consumo de tokens de pensamiento en un 63,4 % con una aceleración de 1,8x y una pérdida de precisión inferior al 1 % frente al base en configuración xhigh.

El objetivo del modelo es resolver el problema del "sobrepensamiento" (overthinking) en modelos de razonamiento: trazas de pensamiento excesivamente largas que incrementan coste, latencia y errores. UkisAI identifica los tokens asociados a ese sobrepensamiento patológico y los penaliza sin atacar directamente la longitud del razonamiento, recuperando después la precisión mediante RL y OPD (on-policy distillation). El resultado son trazas de razonamiento más cortas y menos errores de sobrepensamiento.

Con 179.999.981.459 parámetros totales según los metadatos del Hub y un repositorio de 360 GB, el modelo está orientado a tareas agénticas de horizonte largo (agentes personales, uso de terminal, ingeniería de software) y a generación de código. Su licencia es swift-open-license-1.0, con acceso restringido (gated) y opciones de licencia empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Qwen3.8-Flash-Next; multimodal image-text-to-text |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint evaluado); GGUF y GSQ-RCO GGUF publicados por el autor |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (gated, con licencia empresarial) |
| Formato de pesos | safetensors (repo de 360 GB); GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.8-Flash-Next, una arquitectura MoE multimodal (image-text-to-text) de aproximadamente 180.000 millones de parámetros totales. Swift 1.5 no modifica la arquitectura base, sino que aplica post-entrenamiento sobre ella: se identifican los tokens vinculados a sobrepensamiento patológico y se penalizan sin reducir directamente la longitud del razonamiento, y a continuación se recupera la precisión con RL y OPD. Según el autor, este enfoque produce trazas de razonamiento más cortas y menos errores de sobrepensamiento.

El post-entrenamiento se adapta específicamente a código y trabajo agéntico de horizonte largo (agentes personales, uso de terminal y software engineering). El dataset de entrenamiento declarado es ukisai/Qwen3.8-27B-multi-turn-agent-sft, que según la model card no se usa tal cual, sino re-muestreado y convertido en entornos de RL. El autor también publica métodos de post-entrenamiento propios aplicados a este release. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ("thinking mode") optimizado para eficiencia de tokens: 63,4 % menos tokens de pensamiento y 1,8x de aceleración frente al base, con pérdida de precisión inferior al 1 % en xhigh.
- Generación de código de proyectos completos: en la demo del autor, el modelo construye un juego 3D endless runner funcional en 4 minutos 56 segundos frente a 8 minutos 52 segundos del base.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de trabajo agéntico de horizonte largo: agentes personales, uso de terminal y tareas de ingeniería de software; el autor reporta evaluación en Terminal-Bench 2.1.
- Conversación multi-turno, con dataset de SFT específico de agente multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está post-entrenado específicamente para uso de terminal y tareas agénticas de horizonte largo, y su reducción de tokens de pensamiento abarata las cadenas largas de pasos típicas de este escenario.
- Ingeniería de software asistida: generación de proyectos completos y ejecutables (como el juego de la demo) con menos tiempo de generación que el modelo base, adecuado para asistentes de código integrados en IDE o pipelines.
- Agentes personales multi-turno: el dataset de SFT multi-turno de agente y la eficiencia de razonamiento lo hacen apto para conversaciones largas con muchas llamadas a herramientas.
- Atención al cliente automatizada con razonamiento: la reducción de trazas de pensamiento disminuye la latencia percibida en conversaciones multi-turno sin sacrificar precisión (<1 % de pérdida frente al base).
- Evaluación y despliegue con cuantización GGUF: al publicarse versiones GGUF y GSQ-RCO GGUF, puede desplegarse en entornos con recursos limitados para prototipado y agentes locales.
- Tareas multimodales imagen-texto: al conservar el pipeline image-text-to-text del base, puede usarse en análisis de imágenes con razonamiento asociado, aunque no se detallan capacidades visuales específicas.
- Investigación en eficiencia de razonamiento: como referencia reproducible de post-entrenamiento para reducir sobrepensamiento con pérdida mínima de precisión.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación comparando el base Qwen3.8-Flash-Next BF16 con Swift 1.5 BF16, con columnas de puntuación, tokens de pensamiento (en Terminal-Bench 2.1, tokens totales generados) y medianas. Sin embargo, en la información proporcionada no aparecen los valores numéricos de esa tabla, solo la estructura y las cabeceras.

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 63,4 % menos que el base |
| Aceleracion | 1,8x frente al base |
| Perdida de precision | < 1 % frente al base en xhigh |
| Demo de generacion de codigo | 4 min 56 s (Swift 1.5) vs 8 min 52 s (base) |
| Benchmarks detallados (puntuaciones por tarea) | no disponibles en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 179.999.981.459 parámetros totales, el checkpoint BF16 requiere del orden de 360 GB de VRAM (2 bytes por parámetro), lo que implica múltiples GPU de 80 GB. Las versiones GGUF y GSQ-RCO GGUF publicadas por el autor permiten reducir este requisito mediante cuantización, pero no se especifican tamaños concretos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo, el BF16 exige nodos multi-GPU (clase A100/H100 de 80 GB). No cabe en GPU de consumo en BF16.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles, y llama.cpp/Ollama u otros runtimes GGUF a través de los repositorios GGUF y GSQ-RCO GGUF del autor. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no se publican cifras de throughput; el autor reporta una aceleración de 1,8x y una reducción del 63,4 % de tokens de pensamiento frente al base, y en la demo de código 4 min 56 s frente a 8 min 52 s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next | 179.999.981.459 | no disponible | MoE multimodal, razonamiento eficiente | swift-open-license-1.0 (gated) | Hugging Face, GGUF y GSQ-RCO GGUF |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | MoE multimodal, razonamiento estándar | no disponible | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información es frente a su modelo base: Swift 1.5 reduce un 63,4 % los tokens de pensamiento con 1,8x de aceleración y menos del 1 % de pérdida de precisión en xhigh. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Licencia restrictiva: swift-open-license-1.0 con acceso gated; el uso comercial requiere revisar los términos y posiblemente licencia empresarial (el autor enlaza una sección de "Enterprise licensing").
- Riesgo de alucinación: no se documenta en la información disponible; como modelo de razonamiento, mantiene el riesgo habitual de generar contenido incorrecto con apariencia de seguridad.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; no se especifica la ventana máxima.
- Parametros activos: no disponible, lo que impide estimar con precisión el coste por token en despliegue MoE.
- Efecto del post-entrenamiento: la penalización de tokens de sobrepensamiento podría afectar a tareas que se benefician de razonamiento extenso; el autor solo reporta pérdida <1 % en xhigh, sin datos de otras configuraciones.
- Repositorio de 360 GB: el despliegue en BF16 requiere infraestructura multi-GPU; para entornos modestos es necesario recurrir a las versiones GGUF.
- Datos de benchmarks incompletos en la información disponible: no se pueden verificar las puntuaciones por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Web del autor: https://ukisai.com
- Pagina del producto: https://ukisai.com/products/swift
- Demo jugable: https://ukisai.com/swift-games/flash-next
