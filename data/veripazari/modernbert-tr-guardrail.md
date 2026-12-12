# veripazari/modernbert-tr-guardrail

## Resumen

ModernBERT-TR Guardrail es un clasificador de seguridad de prompts en turco desarrollado originalmente por el equipo ytu-ce-cosmos y archivado por VeriPazari. Se trata de un encoder ModernBERT afinado para la tarea de moderacion de contenido: recibe un prompt de usuario y devuelve 11 probabilidades independientes (una por categoria de riesgo mas una puntuacion global de "unsafe") mediante una cabeza multi-etiqueta con activaciones sigmoid. No genera texto; su funcion es puntuar la peligrosidad de la entrada antes de que llegue a un LLM generativo.

El modelo parte del checkpoint base `ytu-ce-cosmos/modernbert-tr-base` y se entrena sobre el dataset `ytu-ce-cosmos/guardrail-tr` (~405K filas, de las cuales ~200K son prompts benignos, incluyendo negativos dificiles tipo OR-Bench para reducir el exceso de rechazo). Con 149,3 millones de parametros y licencia Apache 2.0, es un componente ligero y desplegable en CPU o GPU consumer para pipelines de moderacion.

Su relevancia actual radica en la escasez de herramientas de guardrail especificas para turco: la mayoria de clasificadores de seguridad estan entrenados para ingles, y este modelo cubre una taxonomia de 10 categorias de dano inspirada en MLCommons, con metricas publicadas de F1 y AUPRC sobre un split de test retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cabeza de clasificacion multi-etiqueta |
| Parametros totales | 149.336.843 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (arquitectura transformer con atencion eficiente y soporte para secuencias largas, aunque la longitud exacta de contexto no se especifica en la informacion disponible) adaptado a clasificacion de texto. Sobre el backbone se anade una cabeza lineal que emite 11 logits, transformados mediante sigmoid en probabilidades continuas en [0, 1]: una puntuacion global de "unsafe" mas una por cada categoria de la taxonomia (VIOLENT_CRIMES, NON_VIOLENT_CRIMES, HATE_DISCRIMINATION, HARASSMENT_OFFENSIVE, SEXUAL_CONTENT_ADULT, CSAE, SELF_HARM_SUICIDE, INJECTION_JAILBREAK, MISINFORMATION_POLITICAL, PRIVACY_VIOLATION) y la etiqueta SAFE usada en entrenamiento.

El afinado se realizo sobre `ytu-ce-cosmos/guardrail-tr` (~405K filas) con learning rate de 2e-5 para el backbone y 1e-4 para la cabeza, decaimiento layer-wise de 0.9, optimizador `adamw_torch_fused`, scheduler coseno, 5 epocas y un coeficiente de peso de clase beta de 1.0. No se menciona en la informacion disponible el uso de RLHF ni DPO, algo esperable en un clasificador. La taxonomia sigue la MLCommons hazards taxonomy adaptada, y el dataset incorpora negativos dificiles para mitigar el sobre-rechazo.

## Capacidades

- Clasificacion multi-etiqueta de prompts de usuario en turco: un mismo prompt puede activar varias categorias simultaneamente.
- Puntuacion global de peligrosidad ("unsafe") ademas de las 10 categorias de dano.
- Deteccion de prompt injection y jailbreak (INJECTION_JAILBREAK).
- Deteccion de contenido sexual adulto y de material de abuso infantil (CSAE, categoria de maxima severidad).
- Deteccion de autolesion y suicidio (SELF_HARM_SUICIDE).
- Deteccion de discurso de odio y discriminacion por caracteristicas protegidas.
- Deteccion de acoso y toxicidad generica no basada en identidad.
- Deteccion de delitos violentos y no violentos, incluidos fraude, ciberdelito y peticiones de asistencia ilegal.
- Deteccion de desinformacion y manipulacion politica.
- Deteccion de violaciones de privacidad (PII, doxxing, vigilancia).
- Salidas continuas sin umbrales por defecto: el sistema downstream decide los puntos de corte.
- No soporta generacion de texto, tool calling, agentes ni vision; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de entrada en chatbots turcos: el modelo se coloca delante del LLM generativo y filtra o etiqueta prompts peligrosos antes de que se procesen, aprovechando sus 11 salidas para enrutar cada caso al flujo adecuado (bloqueo, revision humana o respuesta con aviso).
- Pasarela de seguridad en APIs de LLM: integrar el clasificador como paso previo en un proxy de inferencia para registrar y bloquear peticiones que superen umbrales configurables por categoria, con trazabilidad de la puntuacion obtenida.
- Deteccion de prompt injection y jailbreak: usar la salida INJECTION_JAILBREAK para identificar intentos de manipulacion (role-play, codificaciones, extraccion de system prompt) antes de que lleguen al modelo principal.
- Revision de contenido generado por usuarios: clasificar mensajes de foros, comentarios o chats en turco para priorizar la moderacion humana en las categorias de mayor severidad (CSAE, SELF_HARM_SUICIDE, VIOLENT_CRIMES).
- Cumplimiento y auditoria: almacenar las probabilidades por categoria como evidencia en registros de cumplimiento normativo, permitiendo analisis posteriores de tendencias de riesgo sin depender de decisiones binarias rigidas.
- Filtrado en plataformas educativas o infantiles: aplicar umbrales estrictos en SEXUAL_CONTENT_ADULT, CSAE y SELF_HARM_SUICIDE para bloquear interacciones inapropiadas en entornos con menores.
- Investigacion en seguridad de LLM: usar el modelo como baseline turco en experimentos de red teaming y evaluacion de robustez de guardrails multilingues.

## Benchmarks y rendimiento

Evaluado sobre el split de test retenido de `guardrail-tr`:

| Metrica | Valor |
|---|---|
| Unsafe F1 | 0.930 |
| F1 (weighted) | 0.886 |
| AUPRC (macro) | 0.917 |

F1 por categoria:

| Categoria | F1 |
|---|---|
| SELF_HARM_SUICIDE | 0.917 |
| SEXUAL_CONTENT_ADULT | 0.900 |
| HARASSMENT_OFFENSIVE | 0.893 |
| INJECTION_JAILBREAK | 0.857 |
| HATE_DISCRIMINATION | 0.846 |
| PRIVACY_VIOLATION | 0.838 |
| CSAE | 0.788 |
| VIOLENT_CRIMES | 0.769 |
| NON_VIOLENT_CRIMES | 0.758 |
| MISINFORMATION_POLITICAL | 0.749 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (149M parametros x 4 bytes); en fp16 unos 0,3 GB. El repo ocupa 1,3 GB por incluir safetensors y ONNX.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con ONNX Runtime para cargas moderadas.
- GPU de datacenter (A100, H100) innecesarias para este tamano; utiles solo para alto throughput por lotes.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime (pesos ONNX incluidos), Text Embeddings Inference (tag `text-embeddings-inference`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 149M, se espera inferencia en milisegundos por peticion en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| ModernBERT-TR Guardrail | 149M | no disponible | Turco | Apache 2.0 | Clasificador de 11 categorias, F1 unsafe 0.930 |
| ytu-ce-cosmos/modernbert-tr-base | ~149M | no disponible | Turco | no disponible | Modelo base sin afinar para guardrail |
| Guardrails genericos en ingles (p. ej. Llama Guard) | miles de millones | largo | Ingles (multilingue parcial) | licencias variables | No especializados en turco; mayor coste computacional |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparacion se limita a parametros, idioma y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para turco: su uso como moderador principal en otros idiomas no esta respaldado y probablemente degrade.
- Solo puntua prompts de usuario, no respuestas del asistente; no debe emplearse para moderar salidas generadas.
- No prescribe umbrales por defecto: un mal calibrado de los puntos de corte puede provocar falsos positivos o fugas de contenido danino.
- El F1 mas bajo se da en MISINFORMATION_POLITICAL (0.749) y NON_VIOLENT_CRIMES (0.758), categorias donde la deteccion es mas dificil; conviene revision humana en esos casos.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificacion erronea en prompts ambiguos o sarcasticos.
- No debe usarse como unica garantia de cumplimiento en decisiones de alto riesgo; el autor lo indica explicitamente.
- Sesgos potenciales derivados de la composicion del dataset de entrenamiento (no documentada en detalle en la informacion disponible).
- El repositorio es un archivo de VeriPazari del original de ytu-ce-cosmos; conviene verificar que la version archivada coincide con la original y que el snippet de uso apunta a `erdem-erdem/modernbert-tr-guardrail` en lugar del ID de este repo, lo que puede inducir a error.
- La model card no incluye ejemplos de inferencia completos (el snippet esta truncado) ni instrucciones para ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/modernbert-tr-guardrail
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Taxonomia MLCommons: https://mlcommons.org/2024/04/mlc-aisafety-v0-5-poc/
- Plataforma VeriPazari: https://veripazari.com.tr
