# ZibinDong/G05_ActionCodec2-2nd_DROID

## Resumen

G05_ActionCodec2-2nd_DROID es una política robótica de tipo vision-language-action (VLA) publicada por ZibinDong, investigador vinculado al proyecto ActionCodec2. Se trata de un ajuste fino del modelo base OpenGalaxea/G05 sobre el conjunto de datos DROID, empleando el tokenizador de acciones ActionCodec2 en su variante "2nd" (edición Paper, resolución de 5 mm, presupuesto de 4.096 tokens por perfil). El modelo traduce observaciones visuales y una instrucción en lenguaje natural en secuencias de acciones motoras discretizadas como tokens.

El modelo resuelve el problema de generar comandos de control robótico de alta frecuencia (15 Hz) a partir de dos cámaras y un estado propioceptivo de 8 dimensiones, devolviendo trayectorias de 15 pasos con 8 grados de libertad en espacio de articulaciones (delta_joint). Su relevancia radica en que integra el tokenizador de acciones dentro del propio checkpoint, de modo que la inferencia funciona sin conexión y sin depender del checkpoint base ni de repositorios externos de tokenizadores.

Con 2.225.441.600 parámetros (aproximadamente 2,2 mil millones) y un repositorio de 8,9 GB en formato safetensors, es un modelo de escala media diseñado específicamente para manipulación robótica, no para conversación general. La licencia G0.5 Community restringe el uso comercial, lo que limita su adopción en producción empresarial sin acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en OpenGalaxea/G05, con tokenizador de acciones ActionCodec2 |
| Parametros totales | 2.225.441.600 (2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de inferencia usa CUDA en precisión nativa) |
| Idiomas soportados | no disponible (las instrucciones de tarea se reciben como texto; el tokenizador de texto es Qwen3.5) |
| Licencia | G0.5 Community License (other), no comercial; activos ActionCodec2 empaquetados bajo Apache-2.0; tokenizador Qwen3.5 con licencia propia |
| Formato de pesos | safetensors (repositorio de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del checkpoint OpenGalaxea/G05, un modelo de tipo vision-language-action. La innovación principal no reside en el backbone, sino en el tokenizador de acciones ActionCodec2, descrito en el paper "ActionCodec2: A Streaming Action Tokenizer" (arXiv:2611.15490). Este tokenizador convierte acciones continuas en tokens discretos con un presupuesto de 4.096 tokens por perfil y una resolución de 5 mm en su edición Paper. El checkpoint incorpora sus propios activos: tokenizador de acciones, assets ajustados y tokenizador de texto, de modo que la inferencia es autocontenida tras descargar el repositorio completo.

El entrenamiento se realizó sobre el conjunto de datos DROID, un corpus de manipulación robótica a gran escala. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos deben consultarse en el paper. El adaptador de inferencia convierte las acciones devueltas al límite de 15 Hz del tokenizador, y el modelo opera con dos cámaras (exterior izquierda y muñeca izquierda) redimensionadas a 256 × 256 píxeles.

## Capacidades

- Generación de acciones robóticas de manipulación: devuelve tensores de forma (15, 8) a 15 Hz en espacio delta_joint.
- Percepción visual multimodal: procesa dos flujos RGB (cámara exterior izquierda y cámara de muñeca izquierda) a 256 × 256.
- Comprensión de instrucciones en lenguaje natural: la tarea se pasa como texto y el modelo la condiciona junto con las observaciones.
- Condicionamiento por estado propioceptivo: acepta 8 valores crudos (7 posiciones articulares más estado del gripper).
- Condicionamiento por acción previa: requiere el último vector de acción ejecutado (longitud 8) en cada predicción para mantener continuidad de movimiento.
- Control en bucle cerrado con replanificación: ejecuta 1 acción antes de volver a planificar.
- Inferencia offline autocontenida: no necesita el checkpoint base G0.5 ni otro repositorio de tokenizadores.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso general: no disponible (el modelo está especializado en control robótico).
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica con DROID: el modelo está ajustado específicamente sobre DROID, por lo que se usaría para controlar brazos manipuladores en tareas de recogida y colocación, aprovechando su salida de 15 pasos a 15 Hz y su espacio delta_joint.
- Investigación en tokenización de acciones: sirve como referencia reproducible para evaluar el tokenizador ActionCodec2 frente a alternativas continuas, ya que el checkpoint incluye el vocabulario exacto con el que fue entrenado.
- Evaluación comparativa de políticas VLA: al ser un finetune de G05 sobre DROID, permite aislar el efecto del tokenizador en experimentos controlados.
- Prototipado en laboratorio con una sola GPU: sus 2,2 mil millones de parámetros y su ejemplo de inferencia en CUDA lo hacen viable en entornos académicos con hardware moderado.
- Control de robots con dos cámaras y estado articular: encaja en plataformas que ya exponen observación exterior más muñeca y un vector de 8 valores, sin necesidad de reingeniería del pipeline de percepción.
- Reproducción de resultados del paper: los clientes de evaluación incluidos en el archivo fuente permiten replicar las conversiones de acción específicas de cada benchmark.
- Despliegue en entornos aislados: al funcionar offline tras la descarga, es adecuado para laboratorios con conectividad restringida o requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,2 mil millones de parámetros en safetensors y 8,9 GB de repositorio, una estimación razonable en FP16 ronda los 5-6 GB de pesos, más memoria para activaciones y procesamiento de imagen.
- GPU recomendadas: el ejemplo oficial requiere una GPU compatible con CUDA; no se especifican modelos concretos.
- Cabe en GPU de consumo: probable en tarjetas con 8-12 GB de VRAM o superiores, aunque no está confirmado por el autor.
- Opciones de despliegue: el paquete actioncodec2 con extra `cuda` (incluye Liger y Flash Linear Attention), cargando la política mediante `load_policy` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno verificado: Python 3.12 o superior, compilador C++17, PyTorch 2.7.1 y Transformers 5.14.1.
- Latencia y throughput: no disponibles; solo se indica la frecuencia de control de 15 Hz y la ejecución de 1 acción antes de replanificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-2nd_DROID | 2,2 mil millones | no disponible | VLA sobre DROID | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA general | no disponible | Hugging Face |
| Alternativas VLA de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la G0.5 Community License prohíbe el despliegue comercial sin derechos adicionales; es un bloqueo directo para producción empresarial.
- Especialización estrecha: el modelo está ajustado a DROID y a un espacio de acción delta_joint de 8 dimensiones; no es un modelo de propósito general ni un chatbot.
- Dependencia del vocabulario empaquetado: los IDs de token están ligados a los pesos entrenados, por lo que sustituir el tokenizador o mezclar ediciones (Paper frente a Extended) invalida el checkpoint.
- Requisito de acción previa: la inferencia exige pasar `previous_action` en cada predicción; un vector de ceros solo es válido si se sabe que el movimiento precedente fue nulo.
- Riesgo de alucinación motora: como política generativa, puede producir trayectorias no válidas o inseguras; requiere límites de seguridad externos en un robot real.
- Sesgos: no documentados en la model card; el comportamiento hereda los sesgos del dataset DROID y del modelo base G05.
- Idiomas: no se especifican; las instrucciones de tarea se procesan con el tokenizador Qwen3.5, pero no hay garantía de cobertura multilingüe.
- Contexto: no se documenta la longitud de contexto del backbone, lo que dificulta planificar tareas de horizonte largo.
- Madurez: 58 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente, no un modelo validado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-2nd_DROID
- Paper ActionCodec2: https://huggingface.co/papers/2611.15490
- arXiv: https://arxiv.org/abs/2611.15490
- Página del proyecto: https://zibindong.github.io/actioncodec2-page/
- Código fuente: https://github.com/ZibinDong/actioncodec2
- Modelo base: https://huggingface.co/OpenGalaxea/G05
- Paquete actioncodec2 v0.1.0: https://huggingface.co/ZibinDong/ActionCodec2/resolve/v0.1.0/actioncodec2-0.1.0.tar.gz
