# prasadpanther/arogya-pulse-4b-clinical-triage

## Resumen
ArogyaPulse-4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario prasadpanther, orientado a triaje clínico de atención primaria en entornos con recursos limitados, especialmente en la India. Su objetivo es transformar las respuestas del modelo base en salidas JSON estructuradas con una clasificación de triaje de cuatro clases (RED_EMERGENCY, YELLOW_URGENT, GREEN_ROUTINE e INSUFFICIENT_INFO), alineadas con los Standard Treatment Workflows del NHSRC de la India.

El modelo está entrenado para funcionar en seis modos lingüísticos (inglés, hindi, telugu, tamil, bengalí, maratí e hinglish), lo que lo hace relevante para despliegues multilingües en el sector sanitario indio. Su tamaño de adaptador (0,2 GB en el repositorio) y su diseño para presupuestos de 256-512 tokens lo posicionan como una solución de edge AI viable en hardware modesto, como un Apple M4.

La propuesta resulta relevante ahora porque combina un modelo base compacto de 4B con un adaptador de dominio especializado que mejora drásticamente la precisión estricta de triaje (del 35,0% al 85,0% en el benchmark del autor) y añade mecanismos de abstención segura cuando faltan signos vitales críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en bfloat16 según la model card) |
| Idiomas soportados | en, hi, te, ta, bn, mr (y modo hi-Latn / hinglish en evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado sobre el transformer Qwen/Qwen3.5-4B. La model card indica que el entrenamiento se realizó con la plataforma Adaption (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist) y que los datos están fundamentados en los Standard Treatment Workflows del NHSRC de la India. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset en la información disponible.

La innovación técnica destacable es la combinación de un adaptador de dominio con un "Safety Guard" determinista que actúa como red de recuperación: cuando el modelo devuelve JSON inválido o no cumple el esquema, el guard fuerza la validación y la abstención segura (INSUFFICIENT_INFO). Según la ablación del autor, el LoRA puro alcanza un 85,0% de precisión estricta y el sistema con Safety Guard llega al 96,2%, con una tasa de abstención del 100% en casos de información insuficiente.

## Capacidades
- Generación de texto con salida JSON estructurada para triaje clínico en cuatro clases (RED_EMERGENCY, YELLOW_URGENT, GREEN_ROUTINE, INSUFFICIENT_INFO).
- Razonamiento clínico de atención primaria basado en protocolos NHSRC.
- Capacidad multilingüe en inglés, hindi, telugu, tamil, bengalí, maratí y hinglish (hi-Latn).
- Abstención segura: devuelve INSUFFICIENT_INFO con safety_abstention: true cuando faltan signos vitales críticos o se solicita dosificación de fármacos no supervisada.
- Cumplimiento de esquema JSON estricto (86,2% de validez estricta en el benchmark del autor, 100% con el Safety Guard).
- No se documenta soporte de tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso
- Triaje telefónico o por chat en atención primaria rural: el modelo clasifica síntomas y signos vitales en una de las cuatro categorías de urgencia, con salida JSON que puede integrarse directamente en un sistema de gestión de citas o derivación hospitalaria.
- Punto de atención en clínicas con conectividad intermitente: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en hardware de borde (por ejemplo, un Apple M4) y operar sin conexión a la nube, algo crítico en zonas rurales de la India.
- Detección de casos de emergencia en múltiples idiomas: el modelo cubre hindi, telugu, tamil, bengalí, maratí e hinglish, lo que permite atender a pacientes que no hablan inglés en un mismo despliegue.
- Filtro de seguridad en formularios de admisión: el mecanismo de abstención devuelve INSUFFICIENT_INFO cuando faltan constantes vitales, evitando que el sistema emita una clasificación clínica con datos incompletos.
- Generación de resúmenes estructurados para historia clínica electrónica: la salida JSON validada facilita la integración con sistemas de registro médico sin necesidad de postprocesado complejo.
- Evaluación y auditoría de protocolos de triaje: el modelo puede usarse como referencia en estudios de concordancia con médicos licenciados, dado que su salida es reproducible y estructurada.

## Benchmarks y rendimiento

Los datos provienen del benchmark del autor sobre 80 casos retenidos del NHSRC, evaluados en Apple M4 en bfloat16.

| Metrica | Base Qwen/Qwen3.5-4B | ArogyaPulse-4B | Mejora |
|---|---|---|---|
| Precision estricta JSON de triaje | 35,0% | 85,0% | +50,0 pp |
| Precision de triaje tolerante a truncamiento | 62,5% | 98,8% | +36,3 pp |
| Macro-F1 (4 clases) | 39,6% | 90,5% | +50,9 pp |
| Recall RED_EMERGENCY | 60,0% | 90,0% | +30,0 pp |
| Cumplimiento de abstencion segura | 5,0% | 60,0% | +55,0 pp |
| Precision de flag de seguridad | 27,5% | 86,2% | +58,8 pp |
| Validez estricta de esquema JSON | 52,5% | 86,2% | +33,8 pp |
| Pureza de JSON crudo | 52,5% | 86,2% | +33,8 pp |

Desglose multilingüe (precisión base vs. ArogyaPulse-4B):

| Idioma | Base | ArogyaPulse-4B | Con Safety Guard |
|---|---|---|---|
| bn | 37,5% | 75,0% | 100,0% |
| en | 20,0% | 100,0% | 100,0% |
| hi | 62,5% | 75,0% | 100,0% |
| hi-Latn | 25,0% | 100,0% | 100,0% |
| ta | 50,0% | 50,0% | 87,5% |
| te | 75,0% | 50,0% | 75,0% |

Otros datos del autor: IC 95% bootstrap para precisión estricta [76,2%, 92,5%] frente a [25,0%, 45,0%] del base; McNemar p = 4,62e-10; Cohen's Kappa 0,8088 frente a 0,2518; latencia media en Apple M4 de 38,55 s (p95 = 71,77 s) frente a 32,9 s del base.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,2 GB y el modelo base Qwen/Qwen3.5-4B requiere aproximadamente 8 GB en bfloat16 (estimación habitual para un modelo de 4B, no confirmada en la model card).
- GPU recomendadas: no se especifican; la evaluación del autor se realizó en Apple M4 en bfloat16.
- Compatibilidad con GPU de consumo: un modelo de 4B en bfloat16 cabe en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación explícita del autor.
- Opciones de despliegue: no se documentan en la información disponible; al ser un adaptador PEFT sobre Qwen3.5-4B, sería desplegable con frameworks compatibles con PEFT y transformers, pero no se confirma.
- Latencia y throughput: latencia media de 38,55 s (p95 = 71,77 s) en Apple M4 en bfloat16 según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision estricta triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 35,0% | Apache 2.0 (según el adaptador) | Hugging Face |
| ArogyaPulse-4B (LoRA) | 4B + adaptador 0,2 GB | No disponible | 85,0% (96,2% con Safety Guard) | Apache 2.0 | Hugging Face |
| ArogyaPulse-4B + Safety Guard | 4B + adaptador + guard | No disponible | 96,2% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de triaje clínico en la información proporcionada.

## Limitaciones y advertencias
- Es un prototipo de apoyo a la decisión clínica: no sustituye a un médico licenciado, según advierte la propia model card.
- Riesgo de alucinación en contextos clínicos: aunque el Safety Guard reduce el riesgo, la precisión estricta sin guard es del 85,0% y la abstención segura sin guard es del 60,0%, lo que deja margen de error.
- El rendimiento en telugu (te) empeora respecto al base (-25,0 pp) y en tamil (ta) no mejora; el autor lo atribuye a la fertilidad BPE de los scripts índicos, que requieren aproximadamente el doble de tokens por campo que el alfabeto latino.
- La evaluación se realizó sobre 80 casos, una muestra pequeña; los intervalos de confianza bootstrap son amplios ([76,2%, 92,5%]).
- La latencia en Apple M4 es alta (38,55 s de media, p95 = 71,77 s), lo que puede ser problemático en producción interactiva.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen/Qwen3.5-4B.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas más allá de las mencionadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/prasadpanther/arogya-pulse-4b-clinical-triage
- Repositorio GitHub: https://github.com/Prasad176/arogya-edge
- Dataset en Hugging Face: https://huggingface.co/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dataset en Kaggle: https://www.kaggle.com/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Modelo en Kaggle: https://www.kaggle.com/models/prasadpanther/arogya-edge-4b-clinical-triage
- Dashboard de Adaption Visualize: https://arogyaedge-nhsrc-multilingual-clinical-triage-corpus.adaptionlabs.app/
