# SmashTV/VIVy-LeiyuFusion-v4

## Resumen

VIVy-LeiyuFusion-v4 es un adaptador LoRA de modelado de emociones en chino desarrollado por el usuario SmashTV dentro de su proyecto de investigacion de nucleo de personalidad VIVy. Se construye sobre el modelo base Johnson8187/Chinese-Emotion-Small, un mDeBERTa, y no genera texto: su funcion es estimar senales contextuales (intensidad de "estallido" y "vulnerabilidad") a partir del texto del hablante para que el nucleo de decision de VIVy calibre sus respuestas.

El modelo corresponde a la denominada "solucion hibrida neuronal" de la obra teatral *Leiyu* (Tormenta), fechada el 8 de diciembre de 2026. El checkpoint incluye 993.484 parametros entrenados repartidos entre incrementos de baja jerarquia en las capas query/value de mDeBERTa (rank 16), cabezas multitarea (valencia y activacion del hablante, nueve evaluaciones, intencion, emocion y regulacion) y una puerta de fusion por dimension. Su relevancia es limitada fuera del ecosistema VIVy: no se puede cargar con `AutoModel` ni con PEFT estandar, requiere el cargador personalizado del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16) sobre mDeBERTa de 12 capas con cabezas multitarea y puerta de fusion |
| Parametros totales | 993.484 entrenados (589.824 LoRA + 403.616 cabezas + 44 puerta de fusion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint FP32 de 3.991.261 bytes) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`), 62 tensores FP32; no compatible con GGUF ni safetensors |
| Modelo base | Johnson8187/Chinese-Emotion-Small (revision fija a8b83db21e778e99d56058124eaab4ab99efe598) |
| SHA-256 del checkpoint | c0842650ef62f0482eb2079a88fccf56179c10a22418e55118f3dda09353ee92 |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA, rank 16) aplicado a las matrices query y value de las 12 capas de un mDeBERTa congelado, al que se anaden cabezas multitarea y una puerta de fusion de 44 parametros que aprende, para cada una de las 11 magnitudes continuas, la proporcion de mezcla entre la lectura neuronal y la evaluacion independiente. El entrenamiento de la puerta de fusion se realizo durante 120 epocas (de ahi el sufijo "120" del nombre del archivo).

Los datos de entrenamiento proceden de 13 escenas de *Leiyu* con un total de 1.488 turnos de dialogo, reservando dos escenas adicionales para validacion. La entrada se limita al turno actual, las acotaciones escenicas, el turno inmediatamente anterior de la misma escena y la identidad de hablante y receptor. Las etiquetas incluyen juicios de modelos y reglas, no mediciones psicometricas humanas; las tareas de intencion y emocion heredan la clasificacion del profesor. No se menciona RLHF ni DPO.

## Capacidades

- Estimacion de senales contextuales afectivas: intensidad de estallido y vulnerabilidad del hablante a partir del texto.
- Prediccion de valencia y activacion del hablante.
- Nueve evaluaciones estructuradas adicionales, intencion, emocion y regulacion.
- Fusion aprendida entre lectura neuronal y evaluacion independiente mediante puerta por dimension.
- Procesamiento exclusivamente en chino.
- No genera texto ni mantiene conversaciones; es un componente de percepcion dentro de un pipeline mayor.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Calibracion de respuestas en el nucleo VIVy: dado un turno de dialogo en chino, el modelo estima estallido y vulnerabilidad para que el nucleo de decision ajuste la respuesta generada por otro componente. Es su proposito declarado.
- Analisis de guiones teatrales en chino: procesar escenas de *Leiyu* o textos dramaticos similares para anotar la carga emocional por turno y validar modelos de personajes.
- Investigacion en computacion afectiva: usar el checkpoint como referencia reproducible en experimentos de estimacion de valencia y activacion sobre corpus chinos pequenos, con verificacion de integridad SHA-256.
- Prototipado de agentes conversacionales con modulacion emocional: integrar el adaptador como modulo de percepcion en un pipeline propio que combine clasificacion de intencion y generacion por separado.
- Evaluacion comparativa de adaptadores LoRA sobre mDeBERTa: el checkpoint permite reproducir el flujo de carga personalizado y comparar variantes del proyecto VIVy.
- Validacion de pipelines de carga y numerica en CPU: el ejemplo de la model card (frase "突然接到换组的通知，我有点慌。") sirve como prueba de humo con valores de referencia (estallido de 0,8000 a ~0,6957; vulnerabilidad de 0,5875 a ~0,5378).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa ~4 MB en FP32 y el backbone mDeBERTa debe cargarse aparte, con un consumo tipico de menos de 1 GB en FP32 para un modelo small.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el ejemplo oficial se ejecuta en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: solo mediante el cargador personalizado del repositorio VIVy (`vivy_neural.modules.leiyu_fusion.load_candidate`), con Python 3.11. No es compatible con vLLM, llama.cpp, Ollama, TGI ni PEFT estandar.
- Latencia y throughput: no disponibles; el flujo de demostracion se ejecuta en CPU.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- No es un modelo generativo; no produce respuestas ni dialogo.
- No es cargable con `AutoModel` ni con PEFT estandar; requiere el cargador propio del proyecto VIVy y una revision fija del backbone.
- Entrenado sobre 1.488 turnos de una unica obra teatral; la distribucion de los dialogos diarios difiere y puede producir sobreestimacion de la activacion en frases neutras.
- Las etiquetas provienen de modelos y reglas, no de mediciones psicometricas humanas.
- Uso prohibido por el propio autor para diagnostico psicologico o decisiones de alto impacto sobre personas.
- Solo chino; no hay soporte multilingue.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las estimaciones pueden ser poco fiables fuera del dominio dramatico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SmashTV/VIVy-LeiyuFusion-v4
- Checkpoint directo: https://huggingface.co/SmashTV/VIVy-LeiyuFusion-v4/resolve/main/LeiyuFusion_v4_120.pt
- Repositorio VIVy: https://github.com/Smash-TV/VIVy
- Codigo en revision fija: https://github.com/Smash-TV/VIVy/tree/c18bef875e1157de5aa9d293bbae60c0465c10e8
- Documentacion de entrenamiento e entradas: https://github.com/Smash-TV/VIVy/blob/c18bef875e1157de5aa9d293bbae60c0465c10e8/docs/神经混合方案.md
- Modelo base: https://huggingface.co/Johnson8187/Chinese-Emotion-Small
- Revision fija del modelo base: https://huggingface.co/Johnson8187/Chinese-Emotion-Small/tree/a8b83db21e778e99d56058124eaab4ab99efe598
