# orcarouter/LFM3-1.7B-abliterated-GGUF

## Resumen

LFM3-1.7B-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo orcarouter/LFM3-1.7B-abliterated, un derivado "abliterated" (sin censura) del LFM3 de 1.700 millones de parámetros de Liquid AI. El autor de esta conversión es el usuario orcarouter, que publica pesos listos para llama.cpp y motores compatibles con GGUF, orientados a inferencia local en hardware de consumo. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models), diseñada por Liquid AI para despliegue en el edge con arquitectura híbrida propia de la casa.

La relevancia de esta ficha radica en dos factores. Por un lado, ofrece una alternativa de 1,7B parámetros con contexto amplio y soporte para 17 idiomas (incluido el castellano) que puede ejecutarse en CPU o GPU modesta. Por otro, la variante "abliterated" elimina los mecanismos de rechazo del modelo original, lo que interesa a quienes investigan alineación, evaluación de sesgos o generación sin restricciones, pero también introduce riesgos legales y de seguridad que conviene documentar.

El repositorio está bajo acceso restringido (gated) en Hugging Face: es necesario aceptar condiciones antes de descargarlo. La licencia declarada es lfm1.0 (licencia propia de Liquid AI), con la etiqueta adicional "other" en los tags. El tamaño del repo es de 6,4 GB, coherente con varias cuantizaciones GGUF de un modelo de 1,7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precision (mixed-precision) e imatrix; niveles concretos no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (licencia propia de Liquid AI; tag adicional "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base LFM3-1.7B. Liquid AI ha publicitado su familia LFM como modelos disenados para el edge, pero esta ficha no dispone de datos verificables sobre si emplean transformer puro, arquitectura hibrida con componentes de espacio de estados (SSM) o alguna variante propietaria. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se conoce es el proceso de esta publicacion concreta: se parte de orcarouter/LFM3-1.7B-abliterated, una version del modelo original a la que se le han eliminado (abliterated) las direcciones de activacion asociadas al rechazo, y se convierte a GGUF mediante llama.cpp con cuantizacion de precision mixta e imatrix. Esta tecnica de cuantizacion asigna mas bits a las capas mas sensibles (segun las estadisticas de importancia recogidas con imatrix) y menos a las menos criticas, buscando preservar calidad con menor tamano. No se dispone de informacion sobre la innovacion tecnica del modelo base ni sobre decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Razonamiento y respuesta a instrucciones en 17 idiomas, incluidos castellano, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Generacion sin censura: la variante abliterated elimina los rechazos del modelo base, por lo que responde a peticiones que el original declinaria.
- Inferencia local en llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, etc., segun compatibilidad estandar de GGUF).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere despliegue en infraestructuras tipo Inference Endpoints.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta una version sin mecanismos de rechazo frente a la original, util para analisis comparativos de sesgos y robustez en entornos controlados.
- Evaluacion de tecnicas de abliteration: investigadores pueden medir el impacto de la eliminacion de direcciones de rechazo sobre calidad, coherencia y utilidad en tareas estandar.
- Prototipado local en hardware modesto: con 1,7B parametros y formato GGUF, sirve para probar pipelines de generacion de texto en portatiles o equipos sin GPU dedicada antes de escalar a modelos mayores.
- Generacion de texto multilingue en el edge: su soporte de 17 idiomas y tamano reducido lo hacen adecuado para aplicaciones de traduccion o redaccion asistida en dispositivos con recursos limitados.
- Experimentacion con cuantizacion mixta: el uso de imatrix y precision mixta permite comparar la degradacion de calidad frente a cuantizaciones uniformes, un caso de interes para quienes investigan compresion de modelos.
- Chat conversacional sin restricciones para entornos de investigacion creativa: escritura de ficcion, generacion de dialogos o exploracion de temas sensibles donde el modelo base rechazaria peticiones, siempre con supervision humana y dentro del marco legal aplicable.
- Despliegue en pipelines de CI/CD para pruebas de regresion de modelos: al ser GGUF y ligero, puede integrarse en tests automatizados que verifiquen el comportamiento del modelo ante prompts concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 1,7B parametros en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 1-1,2 GB y las de 8 bits alrededor de 2 GB; los niveles exactos publicados no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) deberia poder ejecutar cuantizaciones de 4-8 bits; en GPU de datacenter (A100, H100) el modelo queda sobredimensionado y solo tendria sentido para servir muchas peticiones en paralelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-abliterated-GGUF (este) | 1,7B | no disponible | lfm1.0 | GGUF, acceso restringido | Variante sin censura, 17 idiomas |
| LFM3-1.7B (original de Liquid AI) | 1,7B | no disponible | lfm1.0 | Pesos originales en HF | Modelo base con alineacion estandar |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | GGUF y safetensors, abierto | Alternativa abierta con contexto largo y tool calling |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | GGUF y safetensors, gated | Muy ligero, contexto amplio, multilingue |

La comparativa se limita a datos publicos de cada familia; no se dispone de resultados de benchmarks de este modelo que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- La variante abliterated elimina los rechazos de seguridad del modelo original: puede generar contenido ofensivo, ilegal o peligroso sin filtros, lo que exige supervision humana y un marco de uso responsable.
- Riesgo de alucinacion: como todo modelo de 1,7B, su capacidad de razonamiento y factualidad es limitada; no debe usarse como fuente de verdad sin verificacion.
- La licencia lfm1.0 es una licencia propia de Liquid AI con posibles restricciones de uso comercial; es imprescindible revisar sus terminos antes de cualquier despliegue productivo. La etiqueta "other" en los tags refuerza la necesidad de leer la licencia completa.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en entornos corporativos.
- No se dispone de informacion sobre la longitud de contexto real, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- El proceso de abliteration puede degradar la coherencia y la calidad general del modelo en comparacion con el original; conviene evaluarlo empiricamente antes de usarlo.
- El soporte de 17 idiomas no garantiza calidad uniforme; el castellano esta incluido, pero no se han publicado evaluaciones por idioma.
- El modelo tiene 1,7B parametros: no es adecuado para tareas que requieran razonamiento complejo, matematicas avanzadas o generacion de codigo de alta calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated-GGUF
- Modelo base (abliterated, safetensors): https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
