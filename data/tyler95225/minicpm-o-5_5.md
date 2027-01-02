# Tyler95225/MiniCPM-o-5_5

## Resumen
MiniCPM-o 5.5 es un modelo omni-modal de agente con arquitectura MoE de 35B parámetros totales y aproximadamente 3B activos (35B-A3B), desarrollado por OpenBMB (grupo asociado a ModelBest). Su rasgo diferencial es ser, según la model card, el primer modelo agente omni-modal nativo en full-duplex: procesa simultáneamente flujos de vídeo y audio en tiempo real mientras habla, razona y ejecuta herramientas, en lugar de alternar turnos de forma tradicional. Este perfil lo sitúa en la intersección de asistentes de voz, agentes autónomos y modelos visión-lenguaje.

Incorpora OmniAgent-Flow con multiplexación por división temporal (TDM), que intercala percepción continua, generación de voz, razonamiento de longitud variable y ejecución de herramientas en una línea temporal unificada. El modelo permite, además, interacción configurable mediante DuFlex y ejecución en paralelo de agentes en primer plano y en segundo plano con CPM-o Desktop. La versión alojada en el repositorio comunitario `Tyler95225/MiniCPM-o-5_5` contiene 35.944.829.138 parámetros en pesos y ocupa 73,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (minicpm-o / minicpm-v) con decodificación full-duplex |
| Parámetros totales | 35.944.829.138 (≈35,9B) |
| Parámetros activos | A3B (≈3B, según denominación 35B-A3B de la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en detalle; la model card menciona optimizaciones de cuantización para despliegue on-device |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (con custom_code) |

## Arquitectura y entrenamiento
MiniCPM-o 5.5 emplea una arquitectura Mixture-of-Experts (35B-A3B) sobre la que se integra una pila omni-modal que combina percepción visual, audio, generación de voz y texto. La innovación clave es OmniAgent-Flow, un esquema de multiplexación por división temporal (TDM) que permite que percepción, síntesis de voz, razonamiento y ejecución de herramientas coexistan en una única línea temporal full-duplex, con adaptación dinámica a la interrupción (barge-in) del usuario y cambios de intención.

En el plano de eficiencia, la model card describe Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificación anticipada de expertos entre capas desde la fase de decodificación hasta la de prefill. Junto con optimizaciones de memoria y cuantización on-device, reporta una reducción de huella de memoria del 82 % (de 42,4 a 7,58 GiB) y de la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s, habilitando interacción local en tiempo real en una iPad M4. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni etapas de RLHF/DPO.

## Capacidades
- Percepción omni-modal continua: vídeo en directo y audio en streaming procesados simultáneamente.
- Generación de voz y conversación full-duplex con manejo de interrupciones (barge-in).
- Razonamiento de longitud variable combinado con ejecución de herramientas (tool calling).
- Agente autónomo (omni-agent) con capacidad any-to-any.
- Ejecución paralela foreground/background con CPM-o Desktop y comunicación mediante AgentBus y memoria compartida.
- Integración con agentes externos de codificación (Codex, Claude Code).
- Comprensión visión-lenguaje y razonamiento de propósito general.
- Multilingüe en inglés y chino.
- Interacción personalizable mediante DuFlex (contexto multimodal, prompts de comportamiento y esquemas de herramientas).

## Casos de uso
- Asistentes de voz en tiempo real: conversación full-duplex con interrupciones naturales, idónea para atención al cliente telefónica o interfaces de voz donde el usuario puede cortar al sistema sin esperar fin de turno.
- Agentes que observan vídeo en directo: monitorización de escenas con audio y vídeo simultáneos, con capacidad de hablar y actuar mientras percibe, útil en videovigilancia o asistencia remota.
- Automatización de tareas con herramientas: el modelo combina tool calling con percepción continua, permitiendo que un agente consulte APIs o ejecute acciones mientras sigue recibiendo contexto audiovisual del usuario.
- Desarrollo asistido por agentes: integración con Codex y Claude Code mediante CPM-o Desktop para despachar tareas de codificación en segundo plano sin bloquear la conversación de primer plano.
- Rehabilitación y accesibilidad: interacción hands-free con respuesta de voz en dispositivos locales (por ejemplo, iPad M4), aprovechando la inferencia on-device con footprints reducidos.
- Sistemas de atención en chino e inglés: despliegue bilingüe en mercados donde se requieren ambos idiomas en un flujo conversacional omni-modal.
- Prototipado de interfaces configurables: uso de DuFlex para definir qué monitoriza el modelo, cuándo interviene proactivamente y cómo muestra sus salidas, sin orquestadores externos con máquinas de estados.

## Benchmarks y rendimiento

La model card afirma SOTA sub-100B en el ámbito omni-modal full-duplex, con las siguientes cifras:

| Benchmark | MiniCPM-o 5.5 | Comparativos citados |
|---|---|---|
| Omni-StreamingEval | 76,6 | — |
| FDB v1.5 | 86,4 | Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v3 | 60,0 | GPT-Live-1: 80,1; Gemini 4 Live: 59,0 (asociación por posición en la model card) |

Nota: la model card asocia los comparativos a cada benchmark mediante la frase "surpassing ... respectively", por lo que las cifras de GPT-Live-1 (80,1) y Gemini 4 Live (59,0) figuran como valores de referencia de modelos competidores; el 80,1 y 59,0 se listan tal cual aparecen. Otros benchmarks de visión-lenguaje y lenguaje se muestran únicamente como imágenes en la model card, sin valores numéricos en el texto disponible.

## Requisitos de hardware
- Repositorio completo: 73,2 GB en downloads (pesos en safetensors y ONNX con código personalizado).
- Huella optimizada: la model card reporta 7,58 GiB con LES 2.0 y optimizaciones on-device (frente a 42,4 GiB sin optimizar).
- GPU recomendadas para inferencia: no especificadas en la información disponible; se menciona soporte en Huawei Ascend, Intel, MetaX y Houmo AI, además de vía FlagOS (FlagRelease).
- Consumo en GPU de consumo: no disponible; se cita ejecución en IA local sobre iPad M4 con las optimizaciones.
- Motores de despliegue disponibles: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; también transformadores con `custom_code` y ONNX.
- Latencia: P95 de decisión por fotograma de 0,88 s tras optimización (frente a 2,28 s sin optimizar).
- Rendimiento completo en GPU de datacenter: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B-A3B (MoE) | No disponible | Sí (nativo) | Apache 2.0 | HF (repo comunitario) + plataforma ModelBest |
| Doubao-Seed-Realtime-1.0 | No disponible | No disponible | Sí | No disponible | Propietario (ByteDance) |
| GPT-Live-1 | No disponible | No disponible | Sí | No disponible | Propietario (OpenAI) |
| Gemini 4 Live | No disponible | No disponible | Sí | No disponible | Propietario (Google) |

## Limitaciones y advertencias
- Repositorio comunitario: el alojamiento pertenece al usuario `Tyler95225` (0 descargas, 0 likes), no a la cuenta oficial de OpenBMB; verificar integridad y origen de los pesos antes de su uso.
- Idiomas limitados a inglés y chino; sin cobertura documentada de castellano.
- Contexto máximo no disponible: no se puede planificar el uso con secuencias largas sin validación empírica.
- Riesgo de alucinación inherente a modelos multimodales; en modo full-duplex y tool calling, las decisiones erróneas pueden afectar acciones ejecutadas en tiempo real.
- Métricas de benchmarks no verificables en texto para visión-lenguaje y lenguaje (solo imágenes en la model card).
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere `custom_code` para cargarse, lo que añade superficie de confianza.
- Requisitos de inferencia on-device dependen de optimizaciones específicas (LES 2.0) y hardware concreto; en otras configuraciones la huella y latencia serán mayores.
- Los datos de más de 73 GB y el empaquetado ONNX+safetensors requieren espacio de almacenamiento significativo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tyler95225/MiniCPM-o-5_5
- GitHub oficial: https://github.com/OpenBMB/MiniCPM-o
- Blog oficial: https://openbmb.cn/en/model/minicpm-o-5-5
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground China: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API China: https://platform.modelbest.cn/console/docs/api/o5_5
- Papers referenciados (arXiv): 2604.27393, 2509.18154, 2408.01800
