# vishwanathtanmai/nova-medical-beta

## Resumen

`nova-medical-beta` es un modelo compacto de clasificación clínica de síntomas en inglés, desarrollado por el usuario de Hugging Face `vishwanathtanmai` (proyecto NOVA). Se trata de un encoder BERT de aproximadamente 65,8 millones de parámetros, entrenado de extremo a extremo con el framework propio `nova-llm 0.7.2` para una tarea concreta: mapear narrativas de síntomas a una de 22 clases diagnósticas.

El modelo destaca por su enfoque en tres etapas: preentrenamiento de lenguaje clínico con modelado de lenguaje enmascarado (MLM), ajuste supervisado de clasificación con `ECALController` y una cabeza de fusión `NOVA-UAC` que combina representaciones neuronales calibradas con rasgos léxicos clínicos. El autor reporta una precisión top-1 del 95,75 % en un conjunto conversacional de 212 muestras y del 98,63 % en un conjunto clínico externo de 731 muestras.

Es relevante por su eficiencia: con unos 39 ms por muestra en CPU, ofrece un clasificador clínico ligero y desplegable en entornos sin GPU. Se publica como versión beta, sin licencia declarada y con un aviso explícito de que no es un dispositivo médico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de fusion NOVA-UAC |
| Parametros totales | 65,80 M encoder + 0,36 M NOVA-UAC = 66,16 M (metadatos Hub: 65.799.958) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors y joblib |
| Tarea | Clasificacion de sintomas a diagnostico (22 clases) |
| Framework de entrenamiento | nova-llm 0.7.2 |
| Latencia media en CPU | ~39 ms / muestra |

## Arquitectura y entrenamiento

El modelo parte de un encoder tipo BERT de 65,80 millones de parámetros y añade una cabeza de fusión `NOVA-UAC` de 0,36 millones de parámetros, con normalización espectral sobre `nova.Engine` (`nova_uac_v0`). El entrenamiento se estructuró en tres fases: (1) preentrenamiento de lenguaje clínico con MLM sobre narrativas de síntomas, con adaptación guiada por ECAL y reducción de perplejidad de 4,81 a 3,33; (2) ajuste supervisado de clasificación en 22 clases con `ECALController` y label smoothing de 0,05, alcanzando un 94,34 % de precisión standalone en validación; y (3) fusión mediante la cabeza `NOVA-UAC`, que integra representaciones neuronales calibradas con representaciones léxicas clínicas para llegar al 95,75 % en held-out.

Los componentes técnicos citados incluyen `CausalLoRALinear` y `ECALController`, propios de `nova-llm 0.7.2`. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición exacta del corpus clínico.

## Capacidades

- Clasificación de narrativas de síntomas en 22 clases diagnósticas.
- Procesamiento de texto clínico en inglés (narrativas conversacionales y descripciones de síntomas).
- Inferencia rápida en CPU (~39 ms por muestra), apta para entornos sin GPU.
- Exposición mediante CLI (`run_nova_medical.py`), servidor REST (`serve_nova_medical.py`) y suite de verificación (`test_nova_medical.py`).
- Fusión de señales neuronales y léxicas mediante la cabeza NOVA-UAC.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Triaje inicial en atención primaria: clasificar la narrativa de síntomas de un paciente en una de 22 categorías para priorizar la consulta; la latencia de ~39 ms en CPU permite integrarlo en formularios web sin infraestructura GPU.
- Asistentes conversacionales de orientación sanitaria: enrutar mensajes de usuarios hacia la especialidad o categoría diagnóstica adecuada antes de derivar a un profesional.
- Procesamiento por lotes de registros clínicos: clasificar grandes volúmenes de notas de síntomas en inglés en pipelines offline, aprovechando el bajo coste computacional del modelo.
- Investigación y prototipado en NLP clínico: servir como línea base reproducible para experimentos de clasificación de síntomas con arquitectura BERT compacta.
- Sistemas de alerta temprana en telemedicina: detectar categorías de riesgo a partir de descripciones textuales y activar protocolos de escalado.
- Integración en APIs REST: el servidor incluido (`serve_nova_medical.py`) permite exponer la clasificación como servicio para aplicaciones móviles o backends hospitalarios.
- Educación médica: herramienta de demostración para ilustrar cómo un modelo compacto puede mapear descripciones de síntomas a diagnósticos.

## Benchmarks y rendimiento

| Benchmark | Muestras | Top-1 | Top-3 | Macro F1 |
|---|---|---|---|---|
| Primary Conversational Test | 212 | 95,75 % (203/212) | No disponible | 95,79 % |
| External Clinical Test | 731 | 98,63 % (721/731) | 99,59 % (728/731) | 98,43 % |

Datos reportados por el autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,16 M de parámetros), aproximadamente 0,3 GB en fp16; el tamaño del repositorio es de 0,3 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU con ~39 ms por muestra. Cualquier GPU consumer (RTX 3060, RTX 4090) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia CLI (`run_nova_medical.py`), servidor REST propio (`serve_nova_medical.py`), y carga directa con `transformers` al ser un modelo BERT en safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~39 ms por muestra en CPU (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nova-medical-beta | 66,16 M | No disponible | Clasificacion de 22 clases clinicas | No disponible | Hugging Face (beta) |
| BioBERT-base | ~110 M | 512 tokens | NLP biomedico general | Apache 2.0 | Hugging Face |
| ClinicalBERT | ~110 M | 512 tokens | NLP clinico general | Apache 2.0 | Hugging Face |
| PubMedBERT | ~110 M | 512 tokens | NLP biomedico general | MIT | Hugging Face |

La comparativa se limita a modelos encoder biomédicos de tamaño similar; no se dispone de datos de rendimiento comparables en la misma tarea de 22 clases. Los modelos de referencia son de propósito general biomédico, mientras que `nova-medical-beta` está especializado en clasificación de síntomas.

## Limitaciones y advertencias

- Modelo en versión beta, con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte no verificados.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Solo soporta inglés; no se documenta comportamiento multilingüe.
- Entrenado para una tarea cerrada de 22 clases; no es un modelo generativo ni un asistente conversacional.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en síntomas ambiguos o fuera de las 22 categorías.
- El propio autor advierte que es para investigación, prototipado y uso educativo, y que no es un dispositivo médico certificado ni sustituye el diagnóstico profesional.
- Los benchmarks reportados provienen del autor y no han sido verificados de forma independiente.
- Longitud de contexto no documentada; puede limitar narrativas clínicas largas.

## Enlaces

- Hugging Face: https://huggingface.co/vishwanathtanmai/nova-medical-beta
- Documentación referenciada por el autor: `NOVA_MEDICAL_BETA_DOCUMENTATION.md` (ruta relativa al repositorio, no disponible como URL directa en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
