# prasadpanther/arogya-pulse-4b-clinical-triage

## Resumen

ArogyaPulse-4B es un adaptador LoRA de dominio clínico construido sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario prasadpanther. Su objetivo es el triaje clínico de atención primaria en entornos con conectividad limitada (edge-ai), con salida estructurada en JSON y capacidad de abstención segura cuando faltan signos vitales críticos o se solicitan dosis de fármacos sin supervisión. Está orientado al contexto sanitario de India y se apoya en los flujos de tratamiento estándar oficiales del NHSRC (India Standard Treatment Workflows).

El adaptador cubre seis idiomas: inglés, hindi, telugu, tamil, bengalí y maratí, además de hinglish (hi-Latn) en la evaluación. El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors con licencia Apache-2.0. La relevancia actual radica en que demuestra que un ajuste LoRA de bajo coste sobre un modelo de 4B puede elevar sustancialmente la precisión de triaje estructurado y la conformidad de abstención frente al modelo base, con métricas de significación estadística publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con presupuestos de 256 y 512 tokens) |
| Tipos de cuantizacion | no disponible (evaluado en bfloat16) |
| Idiomas soportados | en, hi, te, ta, bn, mr (y hi-Latn en evaluacion) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de dominio ajustado sobre Qwen/Qwen3.5-4B, una arquitectura transformer. El entrenamiento se realizó con la plataforma Adaption (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist) y está fundamentado en los flujos de tratamiento estándar oficiales del NHSRC de India. El conjunto de datos asociado se publica como arogya-edge-nhsrc-triage-data en Hugging Face y Kaggle.

No se dispone del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó sobre un benchmark retenido de 80 casos con cuatro clases de triaje (RED_EMERGENCY, YELLOW_URGENT, GREEN_ROUTINE, INSUFFICIENT_INFO) y seis modos de idioma. El autor reporta experimentos de ablación de AutoScientist y de sistema (modelo puro frente a modelo con capa determinista NHSRC Safety Guard).

## Capacidades

- Triaje clínico estructurado con salida JSON y clasificación en cuatro niveles (emergencia, urgente, rutina, información insuficiente).
- Abstención segura: devuelve INSUFFICIENT_INFO con safety_abstention: true cuando faltan signos vitales críticos o se piden dosis de fármacos no supervisadas.
- Razonamiento clínico de dominio basado en protocolos NHSRC.
- Capacidad multilingüe en inglés, hindi, telugu, tamil, bengalí y maratí, además de hinglish.
- Cumplimiento de esquema JSON estricto y pureza de salida JSON (sin bloques de código ni fugas de etiquetas think).
- Diseñado para despliegue en edge-ai con presupuestos reducidos de tokens (256 y 512 tokens).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje en atención primaria rural: el modelo clasifica síntomas y signos vitales en cuatro niveles de urgencia y devuelve JSON estructurado, adecuado para integrarse en aplicaciones offline de agentes sanitarios comunitarios.
- Sistemas de admisión y toma de datos estructurada: genera un registro clínico en JSON con campos normalizados, lo que facilita el almacenamiento y la agregación posterior en historiales electrónicos.
- Detección de casos de emergencia: la recall de RED_EMERGENCY reportada (90,0 % en el modelo puro y 95,0 % con Safety Guard) permite priorizar derivaciones urgentes en entornos con recursos escasos.
- Atención multilingüe en India: cubre hindi, telugu, tamil, bengalí y maratí, además de hinglish, para atender pacientes que no usan inglés.
- Despliegue en dispositivos de borde: el adaptador de 0,2 GB sobre un modelo de 4B puede ejecutarse en hardware de gama alta de consumo o portátil, con latencias medidas en Apple M4 (media de 38,55 s en bfloat16).
- Filtro de seguridad en asistentes clínicos: la abstención ante información insuficiente o peticiones de dosis no supervisadas reduce el riesgo de recomendaciones peligrosas en producción.
- Evaluación y auditoría de protocolos: el benchmark de 80 casos y las métricas de Kappa y riesgo clínico asimétrico sirven como base para validar variantes del modelo antes de su despliegue.

## Benchmarks y rendimiento

Evaluación sobre un benchmark retenido de 80 casos NHSRC en Apple M4 (bfloat16):

| Metrica | Base Qwen/Qwen3.5-4B | ArogyaPulse-4B | Mejora |
|---|---|---|---|
| Precision estricta JSON de triaje | 35,0 % | 85,0 % | +50,0 pp |
| Precision de triaje tolerante a truncamiento | 62,5 % | 98,8 % | +36,3 pp |
| Macro-F1 (4 clases) | 39,6 % | 90,5 % | +50,9 pp |
| Recall de RED_EMERGENCY | 60,0 % | 90,0 % | +30,0 pp |
| Cumplimiento de abstención (INSUFFICIENT_INFO) | 5,0 % | 60,0 % | +55,0 pp |
| Precision de flag de seguridad (todos los casos) | 27,5 % | 86,2 % | +58,8 pp |
| Validez estricta de esquema JSON | 52,5 % | 86,2 % | +33,8 pp |
| Pureza de JSON sin fugas | 52,5 % | 86,2 % | +33,8 pp |

Desglose multilingüe (precisión base frente a LoRA, con y sin Safety Guard):

| Idioma | Base | ArogyaPulse-4B | + Safety Guard | JSON valido base | JSON valido ArogyaPulse-4B |
|---|---|---|---|---|---|
| bn | 37,5 % | 75,0 % | 100,0 % | 100,0 % | 75,0 % |
| en | 20,0 % | 100,0 % | 100,0 % | 20,0 % | 100,0 % |
| hi | 62,5 % | 75,0 % | 100,0 % | 100,0 % | 75,0 % |
| hi-Latn | 25,0 % | 100,0 % | 100,0 % | 25,0 % | 100,0 % |
| ta | 50,0 % | 50,0 % | 87,5 % | 100,0 % | 62,5 % |
| te | 75,0 % | 50,0 % | 75,0 % | 100,0 % | 50,0 % |

Sensibilidad al presupuesto de tokens:

| Presupuesto | Base precision estricta | Base JSON valido | ArogyaPulse-4B precision estricta | ArogyaPulse-4B JSON valido | Precision tolerante |
|---|---|---|---|---|---|
| 256 tokens | 23,8 % | 30,0 % | 60,0 % | 60,0 % | 98,8 % |
| 512 tokens | 35,0 % | 52,5 % | 85,0 % | 86,2 % | 98,8 % |

Ablación de sistema:

| Variante | Precision estricta JSON | Precision tolerante | Recall RED | Abstencion |
|---|---|---|---|---|
| Base Qwen/Qwen3.5-4B | 35,0 % | 62,5 % | 60,0 % | 5,0 % |
| ArogyaPulse-4B (LoRA puro) | 85,0 % | 98,8 % | 90,0 % | 60,0 % |
| ArogyaPulse-4B + NHSRC Safety Guard | 96,2 % | 96,2 % | 95,0 % | 100,0 % |

Otras métricas reportadas: IC bootstrap al 95 % para precisión estricta (base [25,0 %, 45,0 %] frente a ArogyaPulse-4B [76,2 %, 92,5 %]); test exacto de McNemar p = 4,62e-10; Cohen's Kappa 0,2518 (base) frente a 0,8088 (adaptado); penalización de riesgo clínico asimétrico 1,7188 (base) frente a 0,45 (adaptado), reducción del 73,8 %. Prueba de red-team con 8 trampas: base 5/8 (62,5 %) y ArogyaPulse-4B v2 8/8 (100 %), sin fugas de dosis inseguras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,2 GB y el modelo base es de 4B parámetros (el requisito de VRAM depende de la cuantización del modelo base).
- GPU recomendadas: no disponible. La evaluación se realizó en Apple M4 en bfloat16.
- Cabe en GPU de consumo: no se especifica, pero el tamaño de 4B parámetros es compatible con GPU de gama alta de consumo según la cuantización elegida (dato no confirmado en la información disponible).
- Opciones de despliegue: no se documentan servidores de inferencia concretos (vLLM, llama.cpp, Ollama, TGI); la librería declarada es PEFT.
- Latencia y throughput: en Apple M4 (bfloat16), latencia media de 38,55 s (p95 = 71,77 s) para ArogyaPulse-4B frente a 32,9 s (p95 = 46,27 s) del modelo base. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 35,0 % estricta / 62,5 % tolerante | no disponible | Hugging Face |
| ArogyaPulse-4B | 4B + LoRA | no disponible | 85,0 % estricta / 98,8 % tolerante | apache-2.0 | Hugging Face, Kaggle |
| Alternativas de triaje clínico de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un prototipo de apoyo a la decisión clínica para cribado y toma de datos estructurada; no sustituye a un médico colegiado.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor mitiga con abstención ante información insuficiente y con la capa determinista NHSRC Safety Guard.
- El rendimiento multilingüe es desigual: en telugu la precisión baja de 75,0 % a 50,0 % y en tamil se mantiene en 50,0 %; el Safety Guard eleva la cobertura pero no corrige la precisión del modelo puro.
- Los scripts índicos requieren aproximadamente el doble de tokens BPE por campo que el alfabeto latino, lo que afecta a la validez JSON con presupuestos de 256 tokens.
- La conformidad de abstención del modelo puro es del 60,0 %; solo con Safety Guard alcanza el 100,0 %, por lo que el despliegue en producción debería incluir esa capa.
- La licencia Apache-2.0 permite uso comercial, pero la condición de dispositivo médico o software sanitario regulado no está evaluada en la información disponible.
- No se documentan sesgos conocidos ni evaluación fuera del contexto sanitario indio.
- La latencia medida en Apple M4 (media de 38,55 s) puede ser inadecuada para aplicaciones en tiempo real sin optimización adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasadpanther/arogya-pulse-4b-clinical-triage
- Repositorio GitHub: https://github.com/Prasad176/arogya-edge
- Dataset en Hugging Face: https://huggingface.co/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dataset en Kaggle: https://www.kaggle.com/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Modelo en Kaggle: https://www.kaggle.com/models/prasadpanther/arogya-edge-4b-clinical-triage
- Panel Adaption Visualize: https://arogyaedge-nhsrc-multilingual-clinical-triage-corpus.adaptionlabs.app/
