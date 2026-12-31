# oncody/CyberSec-2B-Expert

## Resumen

CyberSec-2B-Expert es un modelo de lenguaje decodificador (decoder-only) de aproximadamente 2.030 millones de parametros (2,03 B), desarrollado desde cero por el autor oncody y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito declarado es el analisis de codigo seguro, el parseo de vulnerabilidades, la inteligencia de amenazas y la forense de registros (log forensics), con un vocabulario especializado de 32.768 tokens basado en BPE a nivel de byte orientado a ciberseguridad.

El modelo se presenta como un entrenamiento from-scratch, no como un fine-tuning de una base existente, lo que lo hace relevante para quienes buscan un modelo pequeno, de licencia permisiva y orientado a dominios de seguridad, desplegable en hardware modesto. La ventana de contexto maxima es de 2.048 tokens, una cifra reducida frente a los modelos actuales de gama similar, lo que limita su uso en tareas que requieran contexto extenso.

En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el 31 de diciembre de 2026. No se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (20 cabezas de atencion, 4 cabezas key-value), 27 capas, hidden size 2560 |
| Parametros totales | ~2,03 B (aproximadamente 2.030 millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor indica entrenamiento en fp16; no se publican pesos cuantizados) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio usa la libreria transformers; no se especifica safetensors ni GGUF en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 27 capas, dimension oculta de 2560 y 20 cabezas de atencion con atencion grouped-query (GQA) usando 4 cabezas key-value, lo que reduce el coste de memoria de la cache KV en inferencia. El vocabulario tiene 32.768 tokens y emplea un tokenizador BPE a nivel de byte especializado en ciberseguridad (Specialized Cybersecurity Byte-Level BPE).

El autor indica que el modelo fue entrenado from-scratch en una unica GPU Tesla T4 en precision fp16. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a dominios de ciberseguridad.
- Analisis de codigo seguro y revision de codigo con foco en vulnerabilidades.
- Parseo de vulnerabilidades (interpretacion de informes y descripciones de fallos de seguridad).
- Inteligencia de amenazas (threat intelligence): procesamiento de texto sobre indicadores y actores de amenaza.
- Forense de registros (log forensics): analisis de logs en contextos de hasta 2.048 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Revision de codigo en busca de vulnerabilidades: el modelo puede analizar fragmentos de codigo (hasta 2.048 tokens) y senalar patrones inseguros, gracias a su entrenamiento especifico en analisis de codigo seguro.
- Triage de vulnerabilidades en pipelines de seguridad: se usaria para resumir y clasificar descripciones de CVE o informes de bug bounty, extrayendo categoria de fallo y criticidad en ingles.
- Analisis de logs de seguridad: con su ventana de 2.048 tokens, resulta adecuado para inspeccionar eventos y alertas de tamano reducido en tareas de forense de registros.
- Enriquecimiento de inteligencia de amenazas: procesamiento de articulos tecnicos, informes de incidentes e IOC en texto para generar resumenes estructurados.
- Asistente de documentacion de seguridad: generacion de explicaciones tecnicas y guias defensivas en ingles a partir de notas o hallazgos.
- Prototipado e investigacion en modelos from-scratch: por su licencia Apache 2.0 y tamano de 2,03 B, sirve como base para experimentos academicos de fine-tuning en seguridad que deben ejecutarse en GPU de gama media (como la Tesla T4 usada en entrenamiento).
- Filtrado y clasificacion de texto con criterios de seguridad: deteccion de contenido malicioso o instrucciones de ataque en textos cortos, integr�ndose como paso previo en un pipeline más amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,03 B de parametros, en fp16 se requieren aproximadamente 4-5 GB solo para pesos; en cuantizacion de 8 bits, unos 2-3 GB, y en 4 bits, alrededor de 1,5-2 GB (estimaciones teoricas; no se publican pesos cuantizados).
- GPU recomendadas: Tesla T4 (hardware usado por el autor en entrenamiento), NVIDIA RTX 3060 12 GB, RTX 4090, L4, A10, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: compatible con transformers y con el ecosistema de inference compatible (endpoints_compatible segun los tags); vLLM, TGI y llama.cpp son viables en teoria, aunque no se confirma la disponibilidad de pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-2B-Expert | ~2,03 B | 2.048 tokens | Ciberseguridad, analisis de codigo y logs | Apache 2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre benchmarks ni especificaciones de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Ventana de contexto reducida (2.048 tokens), insuficiente para bases de codigo extensas, logs largos o conversaciones multi-turno prolongadas.
- Solo soporta ingles, lo que excluye su uso directo en castellano u otros idiomas.
- Entrenado en una sola GPU Tesla T4 en fp16, lo que sugiere un presupuesto de computo limitado y probablemente una calidad inferior en razonamiento general frente a modelos de tamano equivalente entrenados a mayor escala.
- Riesgo de alucinacion: no hay datos publicados sobre evaluacion de fiabilidad ni tasas de alucinacion en dominios de seguridad.
- No se documentan medidas de alineacion (RLHF, DPO), filtros de seguridad ni evaluaciones de sesgos.
- Historial minimo (0 descargas, 0 likes, creado y actualizado el mismo dia) y ausencia de benchmarks publicados: no recomendable para produccion sin evaluacion propia previa.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios, sin restricciones adicionales documentadas.

## Enlaces

- [Modelo en Hugging Face: oncody/CyberSec-2B-Expert](https://huggingface.co/oncody/CyberSec-2B-Expert)
