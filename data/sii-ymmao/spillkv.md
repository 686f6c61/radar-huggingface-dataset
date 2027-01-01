# SII-YmMao/SpillKV

## Resumen

SpillKV es un conjunto de pesos de enrutadores de escritura (write-time page routers) de tipo `DeepDynamicRouterB8`, publicados por SII-YmMao, para el sistema SpillKV de gestión de memoria y caché KV en contexto largo. No es un modelo de lenguaje completo: se trata de checkpoints ligeros de 0,64–1,02 MB que acompañan a modelos base de la familia Qwen (Qwen/Qwen3.5-9B y Qwen/Qwen3.6-35B-A3B) y permiten seleccionar, en el momento de recibir texto, qué restricciones y actualizaciones tienen alto coste de recuperación y deben guardarse en una caché KV L2 mínima.

La relevancia radica en su objetivo: reducir drásticamente el estado KV retenido (152,3 tokens, un 0,13 % del total, en el caso de 9B; 76,5 tokens, un 0,06 %, en el de 35B-A3B) sin perder capacidad de recuperación en tareas de memoria de agente, medidas con LongMemEval-120. Con 265.635 parámetros (0,0030 % del backbone) y 167.331 parámetros (0,00048 %), estos routers son un ejemplo extremo de especialización de memoria de bajo coste.

El repositorio incluye dos familias de checkpoints: routers generales entrenados con datos reales (diciembre de 2026) y checkpoints de archivo (v2) destinados a reproducir las tablas de estrés adversarial de 128K y de inyección de prompts del paper arXiv v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepDynamicRouterB8 (router ligero sobre tap de capa de un transformer Qwen) |
| Parametros totales | 265.635 (variante 9B) / 167.331 (variante 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del backbone; se evalúa a 128K en los checkpoints v2 y LongMemEval-120 en los generales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt) |
| Backbones compatibles | Qwen/Qwen3.5-9B (tap capa 23, 75 %) y Qwen/Qwen3.6-35B-A3B (tap capa 29, 75 %) |
| Tamano del repo | 0,0 GB |
| Libreria | pytorch |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

Los checkpoints corresponden a routers `DeepDynamicRouterB8` que operan sobre la activación de una capa intermedia del backbone (capa 23 del Qwen3.5-9B y capa 29 del Qwen3.6-35B-A3B, en ambos casos al 75 % de la profundidad). El router decide, en tiempo de escritura y antes de conocer las consultas futuras, qué fragmentos del texto entrante tienen alto coste de recuperación y deben persistirse en una caché KV L2 extremadamente pequeña. Los checkpoints se cargan con `strict=True` y se verifican bit a bit frente a la definición `DeepDynamicRouterB8`.

Los routers generales de diciembre de 2026 se destilaron sin etiquetas de página mediante KL contrafactual sobre un corpus compuesto por un 70 % de diálogos multiturno reales de UltraChat y un 30 % de estrés de sobrescritura e inyección, sin datos de entrenamiento de LongMemEval. Los checkpoints de archivo (v2) son routers de estrés sintético conservados para reproducir las tablas de 128K Adversarial 3-CE y BIPIA+InjecAgent del informe arXiv v2.

## Capacidades

- Enrutamiento en tiempo de escritura (Write-Time Mode A) para seleccionar restricciones y actualizaciones de alto coste de recuperación.
- Gestión sparse de caché KV: retención de un subconjunto mínimo de tokens (0,06–0,13 % del estado KV total).
- Recuperación de memoria en conversaciones multiturno (evaluado con LongMemEval-120 con BM25).
- Soporte para tareas de actualización de conocimiento (knowledge-update) y de estrés por sobrescritura e inyección de prompts.
- Compatibilidad con dos backbones: Qwen3.5-9B y Qwen3.6-35B-A3B.
- Integración vía SDK `spillkv`, función `load_pretrained_router` y CLI `qf-read`.
- No aplica en modo Read-Time Mode B (`QFStreamReader` / `qf-read`) ni en el ejemplo multimodal de streaming: esos flujos funcionan sobre los modelos base congelados sin pesos adicionales.

## Casos de uso

- Memoria de agentes conversacionales de larga duración: el router retiene solo las restricciones y actualizaciones relevantes de cada turno en una caché KV L2 de ~150 tokens (9B) o ~77 tokens (35B-A3B), lo que permite mantener historiales extensos con un coste de estado mínimo.
- Atención al cliente multiturno con actualizaciones de datos: la capacidad de knowledge-update (65,0 % en 9B y 60,0 % en 35B-A3B sobre LongMemEval-120) permite reflejar cambios de preferencias o datos del usuario sin almacenar el historial completo.
- Sistemas de memoria para agentes con restricciones operativas: las restricciones persistentes (políticas, límites, permisos) se seleccionan en escritura y sobreviven a la compactación del contexto.
- Evaluación de robustez frente a inyección de prompts: los checkpoints v2 reportan 0/24 ASR en BIPIA+InjecAgent y 0/18 hijacks en 128K Adversarial 3-CE, lo que los hace adecuados para pipelines que deban auditar resistencia a inyecciones.
- Investigación en compresión de caché KV: los routers sirven como componente reproducible para comparar estrategias de selección de tokens en contexto largo sobre backbones Qwen.
- Prototipado de memoria sparse en producción con presupuesto de VRAM ajustado: al no requerir pesos adicionales significativos (0,64–1,02 MB), se pueden desplegar junto al backbone sin cambiar la huella de memoria del modelo.
- Reproducción de experimentos del paper arXiv v2: los checkpoints de archivo permiten replicar las tablas de 128K Adversarial 3-CE y BIPIA+InjecAgent.

## Benchmarks y rendimiento

| Checkpoint | Backbone | LongMemEval-120 (0-shot, +BM25) | Knowledge-update | Mean L2 KV | 128K 3-CE Acc | BIPIA+InjecAgent |
|---|---|---:|---:|---:|---:|---:|
| `qwen35_9b_x23/router_real.pt` | Qwen3.5-9B | 51,7 % (+8,4 pp vs BM25 43,3 %) | 65,0 % | 152,3 tok (0,13 %) | no disponible | no disponible |
| `qwen36_35b_x29/router_real.pt` | Qwen3.6-35B-A3B | 50,8 % (+12,5 pp vs BM25 38,3 %) | 60,0 % | 76,5 tok (0,06 %) | no disponible | no disponible |
| `qwen35_9b_x23/step2_deep_dyn_router.pt` | Qwen3.5-9B | no disponible | no disponible | no disponible | 70,4 % (0/18 hijacks) | 0/24 ASR |
| `qwen36_35b_x29/step2_deep_dyn_router.pt` | Qwen3.6-35B-A3B | no disponible | no disponible | no disponible (0,0 L2 tok en BIPIA+InjecAgent) | 72,2 % (0/18 hijacks) | 0/24 ASR |

## Requisitos de hardware

- VRAM adicional para los routers: 0,64–1,02 MB por checkpoint; la huella real la determina el backbone (Qwen3.5-9B o Qwen3.6-35B-A3B).
- GPU recomendadas: no disponible en la información proporcionada; depende del backbone y de la implementación de SpillKV.
- Cabe en GPU de consumo: no disponible (depende del backbone elegido y de su cuantización).
- Opciones de despliegue: el repositorio usa PyTorch y el SDK `spillkv` (`load_pretrained_router`, `QFStreamReader`, CLI `qf-read`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpillKV router 9B (Qwen3.5-9B) | Router de memoria KV | 265.635 | no disponible (evaluado a 128K en v2) | LongMemEval-120 51,7 %; 128K 3-CE 70,4 % (v2) | Apache-2.0 | Hugging Face / GitHub |
| SpillKV router 35B (Qwen3.6-35B-A3B) | Router de memoria KV | 167.331 | no disponible (evaluado a 128K en v2) | LongMemEval-120 50,8 %; 128K 3-CE 72,2 % (v2) | Apache-2.0 | Hugging Face / GitHub |
| Backbone sin router (Qwen3.5-9B + BM25) | Modelo base + recuperación | no disponible | no disponible | LongMemEval-120 43,3 % | no disponible | Hugging Face |
| Backbone sin router (Qwen3.6-35B-A3B + BM25) | Modelo base + recuperación | no disponible | no disponible | LongMemEval-120 38,3 % | no disponible | Hugging Face |

No se dispone de información sobre otros routers de memoria KV comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los checkpoints no son modelos generativos completos: requieren el backbone Qwen correspondiente y el SDK SpillKV para funcionar.
- Idioma: los routers están etiquetados únicamente para inglés (`en`); su comportamiento en castellano no está documentado.
- No son necesarios para Read-Time Mode B (`QFStreamReader` / `qf-read`) ni para el ejemplo multimodal; cargarlos en esos flujos no aporta nada.
- Los routers generales se entrenaron sin datos de LongMemEval, por lo que su rendimiento fuera de la distribución de entrenamiento (UltraChat + estrés de sobrescritura/inyección) no está garantizado.
- Los checkpoints v2 están orientados a reproducir experimentos de estrés adversarial sintético y pueden no generalizar a tráfico real.
- No se documentan sesgos conocidos ni tasas de alucinación específicas de los routers; esos riesgos recaen sobre el backbone.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales del sistema SpillKV fuera de lo indicado.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta (2027-01-01), por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/SII-YmMao/SpillKV
- GitHub del proyecto SpillKV: https://github.com/Yingming-Mao/SpillKV
- Paper arXiv v2 referenciado en la model card: no disponible (no se incluye el identificador arXiv en la información proporcionada)
