# wzsxb233/CyberFly-01

## Resumen

CyberFly-01 es un checkpoint fusionado (baked) del modelo multimodal MiniCPM-o 4.5 de OpenBMB, publicado por el usuario wzsxb233. Sobre la base congelada de MiniCPM-o 4.5 se aplicó un ajuste ligero de tipo QLoRA/LoRA de solo lenguaje (denominado CyberFly v3), tras lo cual los pesos resultantes se fusionaron en un único artefacto público. El objetivo declarado no es mejorar las capacidades generales del modelo, sino servir de interfaz auditable entre un modelo multimodal y un entorno de IA encarnada (un conector MaleCNS y un cuerpo de mosca simulado en MuJoCo).

El modelo conserva la arquitectura y los módulos multimodales del MiniCPM-o 4.5 original, que quedaron congelados durante el ajuste. El update consistió en 150 pasos supervisados sobre 420 ejemplos de entrenamiento y 20 de evaluación, con 1.916.928 parámetros entrenables. El checkpoint tiene 9.371.787.666 parámetros totales y un repositorio de 18,8 GB en formato safetensors con código personalizado.

Su relevancia es acotada y experimental: se presenta como una pieza de investigación sobre interfaces de modelos multimodales auditables y sobre cómo enrutar estados ocultos de un modelo de lenguaje hacia puertos numéricos declarados. El autor advierte explícitamente que no debe interpretarse como un agente consciente, un cerebro biológico de mosca ni un sistema de vuelo autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-o 4.5, base congelada); ajuste LoRA/QLoRA fusionado |
| Parámetros totales | 9.371.787.666 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el ajuste se hizo en QLoRA) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | Gizzai Sense License v1.1 para el derivado; componentes upstream de MiniCPM bajo sus licencias originales |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

CyberFly-01 parte de `openbmb/MiniCPM-o-4_5` (revisión `503e754207c94da6bb26850b4469f367c9ea3582`), un modelo multimodal que conserva sus módulos de visión y audio congelados. El ajuste CyberFly v3 fue un update de solo lenguaje de 150 pasos supervisados, con 420 ejemplos de entrenamiento y 20 de evaluación, y 1.916.928 parámetros entrenables. No se libera el adaptador LoRA por separado ni el estado del optimizador: el artefacto público es únicamente el checkpoint fusionado junto con tokenizer, configuración, procedencia y sumas de verificación.

La innovación declarada no está en el entrenamiento sino en el empaquetado y la interfaz: el modelo se expone a través de un servicio compatible con MiniCPM (transporte OpenAI, URL local) y un runtime complementario que enruta la salida del modelo hacia un conector MaleCNS y un cuerpo MuJoCo. El connectome y el cuerpo son componentes de runtime separados y no están integrados en los pesos de MiniCPM. La validación del update se limitó a una comprobación fija de decisión textual, no a una competencia conductual amplia.

## Capacidades

- Generación de texto y explicaciones en el marco del protocolo CyberFly (por ejemplo, explicar el estado de la mosca a partir de un JSON de estado).
- Capacidades multimodales heredadas de MiniCPM-o 4.5 (visión y audio), aunque los módulos correspondientes quedaron congelados y no se validaron en este release.
- Integración con un runtime externo que traduce las propuestas del modelo en acciones validadas sobre un cuerpo MuJoCo.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Razonamiento multi-paso y agentes: no se declara como capacidad validada; el modelo emite propuestas que el entorno debe validar.
- Capacidades multilingües: no disponibles; el ejemplo de uso aparece en chino.
- Modo thinking: no disponible en la información proporcionada.
- Generación de voz: no incluida en este artefacto (faltan los assets `token2wav` de MiniCPM); requiere los ficheros del distribución upstream.

## Casos de uso

- Investigación sobre interfaces de modelos multimodales auditables: el checkpoint permite inspeccionar cómo un estado oculto del modelo de lenguaje se enruta a puertos numéricos declarados, con procedencia y checksums incluidos.
- Experimentos controlados de IA encarnada: alimentar la señal del modelo a un conector MaleCNS y a un cuerpo MuJoCo, manteniendo el entorno responsable de las comprobaciones de rango y terminación.
- Demostraciones reproducibles: el release incluye procedencia y sumas de verificación, lo que facilita repetir experimentos con semilla y protocolo fijos.
- Evaluación de protocolos de decisión textual: el autor reporta 40/40 decisiones exactas en el holdout textual fijo v3, útil como banco de pruebas de un protocolo concreto.
- Inspección educativa del enrutamiento de estados: estudiar cómo se mapean direcciones nativas del modelo a ejes del mundo, con la advertencia de que el autor no demuestra que el mapeo sea fiable.
- Integración en pipelines de servicio compatibles con MiniCPM: exponer el modelo en un servicio local (loopback) con transporte OpenAI para prototipos de investigación.

## Benchmarks y rendimiento

| Evaluación | Resultado | Nota |
|---|---|---|
| Holdout textual fijo v3 | 40/40 decisiones exactas | Limitado a ese protocolo textual |
| Puerta física de corriente aprendida | No supera la llegada a 3 mm con retención de 0,5 s | Protocolo candidato declarado |
| Solicitudes nativas ±Z | Caen en plantillas ±Y existentes | Limitación de mapeo de ejes |
| Protocolo de memoria M4b (estado aleatorizado) | Diferencia de grupo −0,20; p exacto de permutación = 0,9326 | Sin efecto positivo específico de olor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los resultados M1–M6 son específicos de protocolo y no deben interpretarse como capacidad general de vuelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.371.787.666 parámetros, en FP16 se requerirían aproximadamente 18,7 GB solo para pesos, más overhead de activaciones y del multimodal.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar A100 40/80 GB o H100 para FP16, y GPUs de consumo de gama alta (RTX 4090, 24 GB) solo con cuantización.
- ¿Cabe en GPU de consumo? Probablemente con cuantización de 8 bits o inferior en GPUs de 24 GB o más; el autor no publica pesos cuantizados.
- Opciones de despliegue: servicio local compatible con MiniCPM con transporte OpenAI (`MINICPM_TRANSPORT=openai`, `MINICPM_BASE_URL`, `MINICPM_MODEL`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CyberFly-01 | 9.371.787.666 | no disponible | Gizzai Sense License v1.1 (derivado) | Hugging Face, 15 descargas |
| MiniCPM-o 4.5 (OpenBMB) | no disponible en la información | no disponible | licencia upstream de MiniCPM | Hugging Face (modelo base) |
| Otros modelos de ~9B multimodales | no disponible | no disponible | variable | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único comparable directo identificable es el propio MiniCPM-o 4.5 del que deriva.

## Limitaciones y advertencias

- El autor prohíbe presentar el checkpoint como agente consciente, cerebro biológico de mosca, controlador clínicamente equivalente o sistema de vuelo autónomo.
- El modelo puede generar texto, planes o explicaciones incorrectas; el runtime debe validar cada campo numérico y el entorno debe aplicar comprobaciones de rango y terminación.
- El update fue de solo 150 pasos y 420 ejemplos; no establece competencia conductual amplia.
- Las solicitudes nativas ±Z caen en plantillas ±Y, y la puerta física de corriente no supera el criterio de llegada y retención declarado.
- El protocolo de memoria M4b no muestra efecto positivo específico de olor (p = 0,9326).
- Los resultados M1–M6 son específicos de protocolo y no deben generalizarse.
- La licencia del derivado es la Gizzai Sense License v1.1; los componentes upstream conservan sus licencias, y no debe asumirse que una licencia downstream sustituya las obligaciones upstream. Revisar `NOTICE.md` antes de uso comercial.
- Este artefacto no incluye los assets de síntesis de voz de MiniCPM; la generación de voz no está disponible desde el repositorio.
- Hereda los sesgos, limitaciones de idioma y limitaciones multimodales del modelo base, no documentados en esta ficha.
- Debe ejecutarse en entorno aislado y supervisado, preferiblemente offline o en loopback.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzsxb233/CyberFly-01
- Modelo base MiniCPM-o 4.5: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio de MiniCPM (OpenBMB): no disponible en la información proporcionada
- Informe técnico CyberFly (M1–M6): no disponible enlace directo en la información proporcionada
- FlyBody / FlyGym / MuJoCo: no disponible enlace directo en la información proporcionada
- Licencia Gizzai Sense License v1.1: referenciada en el repositorio (`LICENSE`)
- NOTICE.md: referenciado en el repositorio
