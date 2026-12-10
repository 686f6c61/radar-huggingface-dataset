# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un ajuste fino (SFT) del modelo Qwen3-1.7B de Alibaba, desarrollado por Convergent Intelligence LLC (division de investigacion) y publicado por el usuario reaperdoesntknow en Hugging Face. Su proposito declarado es el analisis de escenarios tacticos militares desde una doble perspectiva: razonamiento de ataque (como explotaria un adversario la situacion) y razonamiento de defensa (como contrarrestar y sobrevivir). Se presenta como el primer modelo de razonamiento para defensa publicado en Hugging Face.

El modelo parte de la arquitectura transformer de Qwen3-1.7B (28 capas, atencion completa) y aplica una metodologia de entrenamiento propia denominada BiCell Depth Dispersal, que divide las capas por profundidad de abstraccion (capas 0-13 y 14-27) y las entrena de forma asimetrica en tres fases antes de una integracion conjunta. El dataset de entrenamiento es pequeno: 150 escenarios tacticos con cadenas de razonamiento de ataque y defensa.

Es relevante como caso de estudio de ajuste fino de dominio sobre modelos pequenos y de tecnicas de congelacion selectiva de capas, mas que como sistema listo para produccion. Con 1.720 millones de parametros, licencia Apache 2.0 y solo ingles, su interes practico reside en la metodologia de entrenamiento y en el formato de salida estructurado, no en un rendimiento de referencia demostrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, atencion completa |
| Parametros totales | 1.720.040.448 (1,72 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 3,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | ZennyKenny/tactical-military-reasoning-v.1.0 (150 escenarios, licencia MIT) |
| Hardware de entrenamiento | NVIDIA A100 |
| Epocas | 3 |
| Batch size | 2 |
| Learning rate | 2e-5 (AdamW, weight decay 0.01) |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B: un transformer decoder-only de 28 capas con atencion completa (no hibrida ni MoE). Sobre esta base, el autor aplica BiCell Depth Dispersal, una metodologia que particiona las capas en dos zonas segun su profundidad de abstraccion: Zone Lo (capas 0-13) y Zone Hi (capas 14-27). El entrenamiento se divide en tres fases: en la primera se congelan las capas superiores y se entrenan las inferiores; en la segunda se congelan las inferiores y se entrenan las superiores sobre las representaciones ya fijadas; en la tercera se entrenan todas las capas conjuntamente. Los tres pasos hacia atras acumulan gradientes antes de una unica actualizacion del optimizador, de modo que cada zona desarrolla especializacion de forma independiente antes de la integracion.

El dataset es ZennyKenny/tactical-military-reasoning-v.1.0, con 150 escenarios tacticos de doble perspectiva y cadenas de razonamiento de ataque y defensa. El calculo de la perdida se enmascara para aplicarse solo a los tokens del asistente (razonamiento), no a los prompts de escenario. El autor reporta como hallazgo que las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores durante la adaptacion al dominio, lo que sugiere que en SFT de dominio las capas de representacion, y no las de razonamiento, son el cuello de botella. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado en escenarios tacticos, con salida en dos perspectivas (ataque y defensa).
- Razonamiento paso a paso (chain-of-thought) orientado al dominio militar simulado.
- Formato conversacional compatible con `apply_chat_template` de transformers.
- Soporte de tool calling / function calling: no disponible de forma especifica; hereda lo que ofrezca Qwen3-1.7B, no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: analisis de doble perspectiva (atacante/defensor) como formato de salida entrenado.
- Modo thinking del modelo base: Qwen3 genera etiquetas think de forma nativa; el autor recomienda `enable_thinking=False` para obtener una salida mas limpia y respetar el formato estructurado.

## Casos de uso

- Analisis de escenarios tacticos simulados: dado un escenario en texto, el modelo produce razonamiento de ataque y de defensa; util en formacion, wargaming o generacion de material didactico.
- Investigacion sobre ajuste fino de dominio: sirve como caso reproducible de congelacion selectiva de capas y entrenamiento asimetrico sobre un modelo de 1,7 B, con hiperparametros documentados.
- Generacion de contraargumentos en evaluacion de riesgos: el formato de doble perspectiva puede adaptarse a analisis de amenazas en seguridad de la informacion o evaluacion de vulnerabilidades, reformulando los escenarios.
- Prototipado de asistentes de analisis estructurado: el formato de salida en dos bloques (atacante/defensor) sirve de plantilla para pipelines de analisis por pares en dominios no militares.
- Experimentacion con modelos pequenos en hardware limitado: con 1,72 B de parametros cabe en GPUs de consumo, lo que permite probar tecnicas de SFT de dominio sin infraestructura grande.
- Base para nuevos ajustes finos: al ser Apache 2.0 y estar en safetensors, puede reentrenarse o fusionarse con otros adaptadores para dominios alternativos.
- Docencia y divulgacion sobre metodologias de entrenamiento: las tres fases y el hallazgo del gradiente de 1,7x son material concreto para explicar especializacion por profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5-4 GB solo para pesos, mas memoria para el contexto y el estado de atencion; en la practica, entre 5 y 8 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos; a 4 bits: alrededor de 1 GB, con margen para contexto en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput. En A100 fue entrenado, pero la inferencia no requiere esa clase de GPU.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en bf16 y en GPUs de 6 GB o mas con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados de forma explicita en la model card, aunque al ser safetensors estandar pueden convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1,72 B | No disponible | Razonamiento tactico (doble perspectiva) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72 B | No disponible en la informacion | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4 B | No disponible en la informacion | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Modelos de dominio militar publicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada otros modelos publicos de razonamiento tactico con los que comparar directamente; la comparacion mas util es con su modelo base Qwen3-1.7B, del que se diferencia por el ajuste fino de dominio y el formato de salida, no por capacidades generales.

## Limitaciones y advertencias

- Es una version alpha de investigacion, no un sistema de produccion.
- El dataset de entrenamiento es muy pequeno (150 escenarios), lo que limita la profundidad tactica y favorece la memorizacion de formato sobre generalizacion.
- El modo thinking de Qwen3 puede imponer sus etiquetas think y romper el formato estructurado; se recomienda desactivarlo.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en escenarios fuera de la distribucion de entrenamiento, especialmente en detalles tacticos, cifras o procedimientos.
- Sesgos potenciales derivados del dataset y del encuadre militar; el modelo no debe usarse para asesoramiento real en defensa sin validacion humana.
- No es un sistema de armas: realiza analisis y razonamiento, no controla, apunta ni acciona nada, segun el autor.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en contextos sensibles recae en el usuario.
- Longitud de contexto no documentada en la model card; conviene verificar la del modelo base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador: https://convergentintel.com
- Paper Structure Over Scale: https://doi.org/10.57967/hf/5165
- Paper DualMind Methodology: https://doi.org/10.57967/hf/5184
- Paper Discrepancy Calculus: https://doi.org/10.57967/hf/5194
