# prasadpanther/arogya-edge-4b-clinical-triage

## Resumen

ArogyaPulse-4B (repo `prasadpanther/arogya-edge-4b-clinical-triage`) es un adaptador LoRA de dominio construido sobre `Qwen/Qwen3.5-4B`, desarrollado por el usuario prasadpanther, orientado a triaje clínico de atención primaria en entornos con conectividad limitada ("edge"). El modelo clasifica casos clínicos en cuatro categorías (`RED_EMERGENCY`, `YELLOW_URGENT`, `GREEN_ROUTINE`, `INSUFFICIENT_INFO`) y devuelve una salida JSON estructurada, absteniéndose cuando faltan constantes vitales críticas o se solicita dosificación de fármacos sin supervisión.

El entrenamiento se apoya en los Standard Treatment Workflows del NHSRC de India y en la plataforma Adaption (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist). El modelo cubre inglés, hinglish, hindi, telugu, tamil, bengalí y maratí, y se distribuye como adaptador PEFT (0,2 GB en el repositorio) bajo licencia Apache 2.0.

Su relevancia radica en el salto de rendimiento frente al modelo base en una evaluación local de 80 casos: la precisión estricta de triaje JSON pasa del 35,0 % al 85,0 % (+50,0 pp) y el Macro-F1 del 39,6 % al 90,5 % (+50,9 pp), con una reducción del 73,8 % en la penalización asimétrica de riesgo clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `Qwen/Qwen3.5-4B`) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA se distribuye en un repositorio de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en `bfloat16`) |
| Idiomas soportados | en, hi, te, ta, bn, mr, hi-Latn (hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base `Qwen/Qwen3.5-4B` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer decoder-only `Qwen/Qwen3.5-4B`. No se modifican los pesos base; el adaptador se entrena para forzar un formato de salida JSON estricto con cuatro clases de triaje y una política de abstención (`safety_abstention: true` cuando falta información crítica). El pipeline de entrenamiento utiliza Adaption (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist) y datos derivados de los Standard Treatment Workflows oficiales del NHSRC de India.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona una evaluación de ablación con AutoScientist y una red de seguridad determinista ("NHSRC Safety Guard") que se aplica como capa posterior al modelo, no como parte de los pesos. El modelo base emplea etiquetas think; el adaptador se evalúa explícitamente en "Raw JSON Purity (No Fence/Think Leak)", lo que indica que el entrenamiento busca suprimir la fuga de esas etiquetas en la salida final.

## Capacidades

- Clasificación de triaje clínico en cuatro clases: `RED_EMERGENCY`, `YELLOW_URGENT`, `GREEN_ROUTINE` e `INSUFFICIENT_INFO`.
- Generación de salida JSON estructurada y validable contra esquema (86,2 % de validez estricta en el conjunto de evaluación).
- Abstención de seguridad: devuelve `INSUFFICIENT_INFO` con `safety_abstention: true` cuando faltan constantes vitales críticas o se pide dosificación de fármacos no supervisada.
- Soporte multilingüe en inglés, hinglish (`hi-Latn`), hindi, telugu, tamil, bengalí y maratí.
- Razonamiento clínico de dominio acotado a los flujos de tratamiento estándar del NHSRC.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Modo de pensamiento: el modelo base usa etiquetas think; el adaptador está entrenado para no filtrarlas en la salida JSON final.

## Casos de uso

- Triaje en atención primaria rural sin conectividad: el adaptador se ejecuta sobre el modelo base en hardware de borde (la evaluación se hizo en Apple M4 en `bfloat16`) y devuelve una categoría de urgencia en JSON, adecuado para centros de salud con internet intermitente.
- Formularios de admisión estructurados: el modelo convierte texto libre multilingüe (incluido hinglish) en un objeto JSON con campos de triaje, lo que permite integrarlo en sistemas de historia clínica electrónica que consuman JSON validado.
- Detección de casos pediátricos graves: en el ejemplo cualitativo `red_02` (lactante de 10 meses con tiraje costal, FR 56/min, SpO2 89 %) el modelo clasifica correctamente como `RED_EMERGENCY` con JSON válido, escenario típico de derivación urgente.
- Capa de abstención en productos de decisión clínica: cuando el paciente no aporta constantes vitales, el modelo devuelve `INSUFFICIENT_INFO` en lugar de inventar una categoría, lo que reduce el riesgo de falsos negativos en producción.
- Soporte multilingüe para personal sanitario: permite atender consultas en hindi, telugu, tamil, bengalí y maratí con el mismo adaptador, evitando mantener modelos separados por idioma.
- Evaluación y auditoría de protocolos: el JSON estructurado facilita registrar y comparar decisiones de triaje frente a los flujos NHSRC en estudios retrospectivos.
- Prototipado de asistentes de intake clínico: combinado con la red determinista NHSRC Safety Guard, sirve como base para demos y validaciones antes de integrar un modelo de mayor tamaño.

## Benchmarks y rendimiento

Evaluación local en Apple M4 (`bfloat16`) sobre 80 casos retenidos del benchmark NHSRC, 4 clases y 6 modos de idioma:

| Metrica | Base `Qwen/Qwen3.5-4B` | ArogyaPulse-4B | Mejora |
|---|---:|---:|---:|
| Precision estricta JSON de triaje | 35,0 % | 85,0 % | +50,0 pp |
| Precision de triaje tolerante a truncamiento | 62,5 % | 98,8 % | +36,3 pp |
| Macro-F1 (4 clases) | 39,6 % | 90,5 % | +50,9 pp |
| Recall `RED_EMERGENCY` | 60,0 % | 90,0 % | +30,0 pp |
| Cumplimiento de abstencion (`INSUFFICIENT_INFO`) | 5,0 % | 60,0 % | +55,0 pp |
| Precision de bandera de seguridad (todos los casos) | 27,5 % | 86,2 % | +58,8 pp |
| Validez estricta de esquema JSON | 52,5 % | 86,2 % | +33,8 pp |
| Pureza JSON (sin fences ni etiquetas think) | 52,5 % | 86,2 % | +33,8 pp |

Desglose multilingüe (precisión base vs. adaptador, con y sin Safety Guard):

| Idioma | Base | Adaptador | + Safety Guard | JSON valido base | JSON valido adaptador |
|---|---:|---:|---:|---:|---:|
| `bn` | 37,5 % | 75,0 % | 100,0 % | 100,0 % | 75,0 % |
| `en` | 20,0 % | 100,0 % | 100,0 % | 20,0 % | 100,0 % |
| `hi` | 62,5 % | 75,0 % | 100,0 % | 100,0 % | 75,0 % |
| `hi-Latn` | 25,0 % | 100,0 % | 100,0 % | 25,0 % | 100,0 % |
| `ta` | 50,0 % | 50,0 % | 87,5 % | 100,0 % | 62,5 % |
| `te` | 75,0 % | 50,0 % | 75,0 % | 100,0 % | 50,0 % |

Sensibilidad al presupuesto de tokens (efecto de fertilidad BPE en escrituras índicas):

| Presupuesto | Base estricta | Base JSON valido | Adaptador estricta | Adaptador JSON valido | Triaje tolerante |
|---|---:|---:|---:|---:|---:|
| 256 tokens | 23,8 % | 30,0 % | 60,0 % | 60,0 % | 98,8 % |
| 512 tokens | 35,0 % | 52,5 % | 85,0 % | 86,2 % | 98,8 % |

Ablación de sistema (modelo puro vs. capa determinista):

| Variante | Precision JSON estricta | Triaje tolerante | Recall RED | Abstencion |
|---|---:|---:|---:|---:|
| Base `Qwen/Qwen3.5-4B` | 35,0 % | 62,5 % | 60,0 % | 5,0 % |
| ArogyaPulse-4B (LoRA puro) | 85,0 % | 98,8 % | 90,0 % | 60,0 % |
| ArogyaPulse-4B + NHSRC Safety Guard | 96,2 % | 96,2 % | 95,0 % | 100,0 % |

Otras métricas reportadas: IC bootstrap al 95 % (10.000 remuestreos) para precisión estricta de [25,0 %, 45,0 %] en base frente a [76,2 %, 92,5 %] en el adaptador; test exacto de McNemar emparejado con `base_only_ok=3`, `adapted_only_ok=43` y `p = 4,62e-10`; Cohen's Kappa de 0,2518 frente a 0,8088; penalización asimétrica de riesgo clínico de 1,7188 frente a 0,45 (reducción del 73,8 %); latencia media en Apple M4 de 32,9 s (`p95=46,27 s`) en base frente a 38,55 s (`p95=71,77 s`) en el adaptador. En la prueba de red-team de 8 trampas, el base pasa 5/8 y el adaptador 8/8, ambos con 0 fugas de dosificación insegura.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; el modelo base `Qwen/Qwen3.5-4B` debe cargarse aparte con sus pesos completos.
- VRAM estimada: no disponible en la información proporcionada; con un modelo base de 4B en `bfloat16` se requiere aproximadamente 8 GB de VRAM, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no disponible; la evaluación se realizó en Apple M4 en `bfloat16`, lo que indica que el modelo cabe en hardware de consumo con memoria unificada.
- Opciones de despliegue: no disponible; la librería declarada es PEFT, por lo que se asume carga mediante `peft` sobre el modelo base, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en Apple M4: 38,55 s de media (`p95=71,77 s`) por caso en el adaptador, frente a 32,9 s (`p95=46,27 s`) en el base. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen/Qwen3.5-4B` (base) | 4B | no disponible | 35,0 % precisión estricta, Macro-F1 39,6 % | Apache 2.0 (según el adaptador) | Hugging Face |
| ArogyaPulse-4B (este modelo) | 4B + LoRA | no disponible | 85,0 % precisión estricta, Macro-F1 90,5 % | Apache 2.0 | Hugging Face, Kaggle |
| Otros modelos de triaje clínico de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas frente a otros adaptadores clínicos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un prototipo de apoyo a la decisión clínica: no sustituye a un médico colegiado, según advierte el propio autor.
- El rendimiento en tamil y telugu no mejora o empeora: telugu cae del 75,0 % al 50,0 % (-25,0 pp) y tamil se mantiene en el 50,0 %; el adaptador no es fiable de forma uniforme en todos los idiomas declarados.
- La salida JSON estricta sin la capa Safety Guard es del 86,2 %; en producción se recomienda aplicar la capa determinista, que eleva la precisión estricta al 96,2 % y la abstención al 100,0 %.
- El cumplimiento de abstención del adaptador puro es del 60,0 %, insuficiente para uso clínico sin la red de seguridad.
- Riesgo de truncamiento en escrituras índicas: el BPE consume aproximadamente el doble de tokens por campo que en latín, por lo que presupuestos de 256 tokens degradan la precisión al 60,0 %.
- La evaluación se basa en 80 casos retenidos, una muestra pequeña; los intervalos de confianza son amplios (por ejemplo, [76,2 %, 92,5 %] en el adaptador).
- La latencia en Apple M4 (38,55 s de media, `p95=71,77 s`) puede ser inadecuada para triaje en tiempo real sin optimización adicional.
- No se documentan sesgos demográficos ni evaluaciones de robustez fuera del conjunto NHSRC; la generalización a otras poblaciones o sistemas sanitarios no está validada.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad clínica y regulatoria del despliegue recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasadpanther/arogya-edge-4b-clinical-triage
- Modelo en Kaggle: https://www.kaggle.com/models/prasadpanther/arogya-edge-4b-clinical-triage
- Repositorio GitHub: https://github.com/Prasad176/arogya-edge
- Dataset en Hugging Face: https://huggingface.co/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dataset en Kaggle: https://www.kaggle.com/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dashboard Adaption Visualize: https://arogyaedge-nhsrc-multilingual-clinical-triage-corpus.adaptionlabs.app/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
