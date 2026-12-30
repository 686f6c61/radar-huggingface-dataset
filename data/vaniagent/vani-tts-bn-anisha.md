# VaniAgent/vani-tts-bn-anisha

## Resumen
Vani TTS — Bengali (Anisha) es un modelo de sintesis de voz (text-to-speech) en bengali desarrollado por VaniAgent, disenado para agentes de voz en tiempo real, centros de llamadas con IA y telefonia en la India. Se presenta como un modelo compacto de aproximadamente 240 MB con 6 capas y arquitectura de streaming, capaz de operar en CPU sin GPU y a velocidad superior al tiempo real sobre dos nucleos fisicos.

El modelo deriva de un ajuste fino del modelo base `dheeyantra/pravega-pocket-tts` y ofrece una voz femenina en bengali (bn) con salida a 24 kHz, PCM con signo de 16 bits y mono, apta para reescalado posterior a los 8 kHz tipicos de las llamadas telefonicas y sistemas IVR. Segun la model card, alcanza una similitud de hablante de 0,9748 (97,5 %) frente a la grabacion original de estudio en frases no vistas y una puntuacion NISQA-TTS de 4,464 sobre 5,0.

Es relevante ahora porque propone un despliegue de TTS regional de bajo coste sin infraestructura GPU, orientado a recordatorios de pago, avisos de OTP, confirmaciones de cita y soporte al cliente en bengali. No obstante, el repositorio de Hugging Face solo aloja muestras de audio: no se publican pesos, tokenizadores ni codigo de inferencia, y el acceso se gestiona a traves de vaniagent.com bajo una licencia de investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de streaming con 6 capas (no se detalla el tipo exacto) |
| Parametros totales | no disponible (huella del modelo de ~240 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 en las evaluaciones publicadas; no se detallan otras cuantizaciones |
| Idiomas soportados | bengali (bn) |
| Licencia | other (research preview, base no comercial) |
| Formato de pesos | no disponible (el repositorio solo contiene muestras de audio) |

## Arquitectura y entrenamiento
La model card describe un modelo TTS de streaming de 6 capas y aproximadamente 240 MB, disenado para inferencia en CPU a velocidad superior al tiempo real con dos nucleos fisicos. El modelo es un ajuste fino del modelo base `dheeyantra/pravega-pocket-tts`, del que no se proporcionan detalles sobre numero de parametros, composicion del dataset de entrenamiento, tokens procesados ni si se emplearon tecnicas de RLHF o DPO. La salida se genera a 24 kHz, PCM con signo de 16 bits y mono.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona evaluacion en FP32 sobre CPU y comparaciones directas con grabaciones humanas de estudio mediante WavLM-SV, NISQA-TTS, NISQAv2 y ratio de duracion, pero no detalla el procedimiento de entrenamiento ni los datos utilizados.

## Capacidades
- Sintesis de voz en bengali con voz femenina ("Anisha").
- Streaming en tiempo real con latencia baja, orientado a agentes de voz.
- Ejecucion en CPU sin GPU, con huella de ~240 MB y bajo consumo de RAM por proceso.
- Salida de audio a 24 kHz, 16 bits con signo, mono, preparada para reescalado a 8 kHz en telefonia e IVR.
- Fidelidad de hablante alta: 0,9748 de similitud WavLM-SV frente a la grabacion original.
- Ritmo conversacional natural: ratio de duracion de 0,979x respecto al hablante humano.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al tratarse de un modelo TTS.

## Casos de uso
- Atencion al cliente automatizada en bengali: el modelo puede generar respuestas habladas en tiempo real dentro de agentes de voz para soporte telefonico, gracias a su streaming en CPU y a su cadencia conversacional.
- Recordatorios de pago y avisos de EMI: la model card incluye muestras especificas para recordatorios de cuotas mensuales, lo que lo hace adecuado para notificaciones financieras automatizadas.
- Avisos de seguridad y OTP: puede leer codigos de verificacion y advertencias de no compartirlos, con pronunciacion clara de digitos y mensajes de seguridad.
- Confirmaciones de citas y logistica: genera mensajes de confirmacion de citas y actualizaciones de estado de pedidos, con salida apta para telefonia.
- Sistemas IVR y callbacks automaticos: la salida a 24 kHz mono permite reescalar a 8 kHz para integracion en centralitas y flujos IVR.
- Despliegue en edge o on-premise sin GPU: al ejecutarse en CPU con ~240 MB, es adecuado para instalaciones regionales de bajo coste donde no hay servidores GPU.
- Pruebas de concepto de voces regionales en bengali: util para evaluar calidad y latencia antes de contratar acceso comercial a traves de vaniagent.com.

## Benchmarks y rendimiento

| Metrica | Grabacion original de estudio | Vani TTS (Anisha) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9748 | 97,5 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,343 | 4,464 | +0,121 (102,8 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,293 | 4,470 | +0,177 |
| Ritmo (ratio de duracion) | 1,000x | 0,979x | Dentro del ~2 % del ritmo humano |

Las metricas se obtuvieron sobre 8 frases no vistas, en CPU y FP32, comparando la grabacion humana original con el modelo sobre el mismo texto. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware
- VRAM: no requiere GPU; la model card indica ejecucion en CPU con cero coste de GPU.
- Huella de memoria: aproximadamente 240 MB por proceso, con bajo consumo de RAM adicional.
- CPU: disenado para funcionar a velocidad superior al tiempo real sobre 2 nucleos fisicos.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Opciones de despliegue: la model card menciona API de streaming en tiempo real y paquete autoalojado para CPU a traves de vaniagent.com, asi como integracion con telefonia; no se indican frameworks concretos como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras concretas mas alla de la afirmacion de streaming en tiempo real sobre 2 nucleos de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vani TTS — Bengali (Anisha) | TTS bengali, voz femenina | ~240 MB, 6 capas | no disponible | Similitud 0,9748; NISQA-TTS 4,464 | other (no comercial, research preview) | Solo muestras en HF; pesos via vaniagent.com |
| dheeyantra/pravega-pocket-tts | TTS (base) | no disponible | no disponible | no disponible | no disponible | Modelo base referenciado |
| Otras voces VaniAgent (hindi: Nivedita, Charvi, Ananya, Arjun, Kavya) | TTS hindi | no disponible | no disponible | no disponible | other | Repositorios HF de muestras |

No se dispone de datos publicados de modelos comparables de TTS en bengali en la informacion proporcionada.

## Limitaciones y advertencias
- No se distribuyen pesos, tokenizadores ni codigo de inferencia en Hugging Face; el repositorio solo contiene muestras de audio y el acceso a pesos se gestiona a traves de vaniagent.com.
- La licencia es "other", de investigacion y no comercial, heredada del modelo base `dheeyantra/pravega-pocket-tts`; el uso comercial requiere contacto con VaniAgent.
- El modelo es un "research preview"; no hay garantias de soporte ni de estabilidad para produccion.
- Solo soporta bengali (bn); no hay datos sobre otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion, aunque al ser un modelo TTS el riesgo principal es de pronunciacion incorrecta o artefactos de audio, no de alucinacion textual.
- Las metricas publicadas se basan en solo 8 frases no vistas, una muestra pequena.
- No se especifica el tipo exacto de arquitectura ni el proceso de entrenamiento, lo que limita la evaluacion tecnica independiente.
- Al no haber pesos publicos, no es posible verificar las metricas ni reproducir los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-bn-anisha
- Sitio web de VaniAgent: https://vaniagent.com
- Modelo base: dheeyantra/pravega-pocket-tts
- Voces hindi de VaniAgent:
  - https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
  - https://huggingface.co/VaniAgent/vani-tts-hi-charvi
  - https://huggingface.co/VaniAgent/vani-tts-hi-ananya
  - https://huggingface.co/VaniAgent/vani-tts-hi-arjun
  - https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Muestras de audio: https://huggingface.co/VaniAgent/vani-tts-bn-anisha/resolve/main/samples/
