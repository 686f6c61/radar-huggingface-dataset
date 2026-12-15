# Walkowicz/kairos-sotos-3.0-1.7b

## Resumen

Kairos Sotos 3.0 · 1.7B es un modelo de lenguaje afinado para auditoría defensiva de ciberseguridad y privacidad, desarrollado por Walkowicz sobre el modelo base LiquidAI/LFM3-1.7B. Está diseñado para responder en inglés y portugués de Brasil (50/50) a preguntas relacionadas con AppSec, cumplimiento normativo (GDPR, LGPD), OWASP y CWE, en un formato conversacional. Su propuesta principal es ofrecer un modelo compacto (1,7B parámetros) que, según el autor, supera a su versión anterior de 4B en una suite de evaluación de seguridad de 25 casos y en una evaluación ciega de 200 preguntas, con un tamaño de 1,26 GB en cuantización Q5_K_M y una velocidad de 160,22 tok/s en una RTX 3060.

El modelo se distribuye exclusivamente en formato GGUF, orientado a su uso con Ollama y otros runners compatibles con GGUF. Está pensado para despliegues locales y privados, un aspecto relevante en el dominio de la ciberseguridad y el cumplimiento normativo, donde el procesamiento de datos sensibles en la nube puede ser problemático. La licencia es lfm1.0 (licencia del modelo base LiquidAI), lo que impone restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q5_K_M; no se enumeran todas las variantes disponibles) |
| Idiomas soportados | en, pt (portugues de Brasil, reparto 50/50 segun la model card) |
| Licencia | lfm1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. El modelo es un fine-tune de LiquidAI/LFM3-1.7B, y la model card menciona el uso de Unsloth en el proceso de entrenamiento (tag `unsloth`), pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable que se menciona es el resultado del ajuste: el autor afirma que el modelo de 1,7B supera a la version anterior de 4B (Kairos Sotos 2.0) en la suite de seguridad de 25 casos y en una evaluacion ciega de 200 preguntas, manteniendo un tamano reducido de 1,26 GB en Q5_K_M. Tambien se menciona una edicion MLX para Apple Silicon, publicada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y portugues de Brasil.
- Auditoria defensiva de ciberseguridad y privacidad, con enfasis en AppSec.
- Cobertura de marcos y catalogos de seguridad: OWASP, CWE, GDPR y LGPD.
- Evaluacion de cumplimiento normativo y privacidad de datos.
- Razonamiento sobre casos de seguridad en formato de preguntas y respuestas.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Revision de codigo orientada a AppSec: el modelo puede analizar fragmentos de codigo y senalar posibles vulnerabilidades mapeadas a CWE y OWASP, aprovechando su ajuste especifico en estos catalogos.
- Auditoria de cumplimiento GDPR/LGPD: puede responder preguntas sobre requisitos de privacidad y evaluar si una practica descrita cumple con las obligaciones de estos marcos, en ingles o portugues de Brasil.
- Asistencia en triage de hallazgos de seguridad: dado su enfoque defensivo, puede ayudar a clasificar y priorizar alertas o hallazgos en un flujo de trabajo de seguridad.
- Formacion y concienciacion: puede generar explicaciones sobre riesgos de seguridad y buenas practicas para equipos no tecnicos, en un formato conversacional.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en GGUF con Ollama, permite procesar datos sensibles sin enviarlos a servicios en la nube, algo relevante en auditorias de privacidad.
- Soporte bilingue para equipos en Brasil: su reparto 50/50 entre ingles y portugues de Brasil lo hace adecuado para organizaciones que operan en ambos idiomas y necesitan respuestas consistentes en materia de seguridad y cumplimiento.
- Evaluacion rapida de politicas y configuraciones: puede revisar descripciones de configuraciones o politicas y senalar posibles incumplimientos de controles de seguridad.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor en la model card son los siguientes:

| Evaluacion | Resultado | Referencia comparativa |
|---|---|---|
| Suite de seguridad de 25 casos | 249,0 / 250 (9,96/10), PT-BR 50/50 | no disponible |
| Evaluacion ciega (200 preguntas) | 187 / 200 (93,5%) | 169 / 200 de Sotos 2.0 4B |
| Velocidad en RTX 3060 | 160,22 tok/s | 35,91 tok/s de la version 4B (4,46x) |
| KDS v1 · Promptfoo | 26/28 · 5/5 (92,9% KDS) en Q5_K_M | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,26 GB en cuantizacion Q5_K_M, segun el tamano del artefacto indicado por el autor.
- GPU recomendadas: el autor reporta 160,22 tok/s en una RTX 3060; no se detallan otras GPU.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas como la RTX 3060 y superiores; el tamano de 1,26 GB en Q5_K_M permite ejecutarlo en GPU de gama media y baja.
- Opciones de despliegue: GGUF con Ollama (tag `ollama`), y runners compatibles con GGUF como llama.cpp; existe una edicion MLX para Apple Silicon en un repositorio separado.
- Latencia y throughput estimados: 160,22 tok/s en RTX 3060 con Q5_K_M, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.0 · 1.7B | 1,7B | no disponible | 187/200 en evaluacion ciega; 160,22 tok/s en RTX 3060 | lfm1.0 | GGUF en Hugging Face; edicion MLX |
| Kairos Sotos 2.0 4B | 4B | no disponible | 169/200 en evaluacion ciega; 35,91 tok/s en RTX 3060 | no disponible | no disponible |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1,7B, puede generar respuestas incorrectas o inventadas, especialmente fuera de su dominio de ajuste; en ciberseguridad y cumplimiento, las respuestas deben verificarse contra fuentes oficiales.
- Limitaciones de contexto e idioma: solo se declaran ingles y portugues de Brasil; no se especifica la longitud de contexto, lo que limita la planificacion de tareas con documentos extensos.
- Restricciones de licencia: la licencia lfm1.0 puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en produccion.
- Caveat para produccion: los benchmarks publicados son internos del autor (suite de 25 casos, evaluacion ciega de 200 y KDS v1) y no corresponden a benchmarks estandar reconocidos; deben interpretarse con cautela.
- El modelo esta orientado a seguridad defensiva; no se documenta su comportamiento ante solicitudes ofensivas ni sus salvaguardas en ese aspecto.
- No se menciona soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b
- Edicion MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Artefacto GGUF Q5_K_M: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/kairos-sotos-3.0-1.7B.Q5_K_M.gguf
