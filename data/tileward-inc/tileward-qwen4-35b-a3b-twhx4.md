# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4

## Resumen

Tileward-Qwen4-35B-A3B-TWHX4 es una versión comprimida y cuantizada a 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, desarrollada por Tileward-Inc. Se trata de un transformer con arquitectura Mixture of Experts (MoE) que conserva la estructura del modelo original pero reduce el peso en disco de 113,65 GB a 45,36 GB, un 60% menos. La compresión se basa en el esquema propietario TWHX4, una variante de TWX4 con una tabla de búsqueda ampliada.

El modelo resuelve el problema del coste de despliegue de un MoE de gran tamaño: permite ejecutar un modelo de 35B parámetros totales en una sola GPU profesional con un consumo de memoria mucho menor (21,8 GiB cargado frente a 66,3 GiB del original en una RTX PRO 6000 Blackwell). Según el autor, el rendimiento se mantiene prácticamente a la par del release FP8 de Qwen en conocimiento, ciencia, matemáticas y function calling, con una caída medible en instrucciones, código y tareas de agente.

Es relevante para equipos que necesitan servir un modelo de razonamiento y agentes de gama alta con restricciones de VRAM, ya que multiplica por casi cuatro la caché KV disponible (6.001.555 tokens frente a 1.624.264 del original al 90% de la tarjeta) y reduce la memoria del servidor de 70,2 GiB a 40,1 GiB. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parámetros totales | 35B (heredados del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | soporta al menos 1.040.384 tokens (prueba de hechos ocultos superada 80 de 80); longitud máxima oficial no disponible |
| Tipos de cuantización | 4 bits, esquema TWHX4 (TWX4 con tabla de búsqueda ampliada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (tamaño en disco 45,36 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales, y aplica una compresión post-entrenamiento al esquema TWHX4 de Tileward. No se trata de un reentrenamiento ni de un destilado: los pesos se cuantizan a 4 bits con una tabla de búsqueda de mayor tamaño que la del esquema TWX4 estándar, lo que según el autor mejora la fidelidad de la representación. El resultado ocupa 45,36 GB en disco, frente a los 60,17 GB del release FP8 de Qwen y los 113,65 GB de los pesos originales.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni sobre si hubo RLHF o DPO, ya que la model card no lo detalla. La innovación técnica destacable es el propio esquema de compresión TWHX4 y la evidencia empírica aportada por el autor: un 89,8% de coincidencia en la siguiente palabra con el original, una tasa de hechos inventados del 4,4% frente al 5,0% del original, y una recuperación perfecta de hechos ocultos hasta 1.040.384 tokens (80 de 80 en ambos casos).

## Capacidades

- Generación de texto y razonamiento general, con resultados altos en MMLU (82,2) y MMLU-Pro con thinking off (80,6).
- Razonamiento científico y matemático de nivel alto: GPQA Diamond 87,2 y AIME 2025 96,7.
- Generación de código: LiveCodeBench v6 con pass@1 de 69,7.
- Tool calling y function calling: BFCL v4 con 71,3% de precisión y 594 de 600 llamadas correctas con thinking activado.
- Capacidades de agente multi-paso: SWE-bench Verified 73,2 resueltos y Terminal-Bench 2.0 con 66,3%.
- Seguimiento de instrucciones: IFEval con 81,7% en prompt-level strict.
- Modo thinking (etiquetas think) herado del modelo base, con impacto medido en tareas de function calling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Agentes de resolución de incidencias en repositorios: con un 73,2 en SWE-bench Verified y 48,7 en DeepSWE v1.1, el modelo puede integrarse en pipelines tipo mini-swe-agent para abrir pull requests y corregir bugs en producción con un coste de VRAM reducido.
- Automatización de terminal y operaciones: Terminal-Bench 2.0 con 66,3% de acierto lo hace apto para agentes que ejecutan comandos, diagnostican entornos y resuelven tareas de administración de sistemas en un sandbox.
- Asistentes con function calling en producción: el 71,3% en BFCL v4 y 594 de 600 llamadas correctas permiten construir asistentes que consultan APIs, bases de datos y servicios internos con una tasa de error baja.
- Razonamiento matemático y científico asistido: AIME 2025 (96,7) y GPQA Diamond (87,2) lo sitúan como candidato para tutores técnicos, validación de demostraciones y apoyo a investigación en dominios STEM.
- Análisis de documentos largos: la ventana de caché de 6.001.555 tokens al 90% de una RTX PRO 6000 Blackwell y la recuperación de hechos hasta 1.040.384 tokens permiten procesar corpus extensos, contratos o expedientes completos en una sola sesión.
- Generación de código en CI/CD: con LiveCodeBench v6 en 69,7 y tool calling, puede integrarse en pipelines para revisar diffs, generar tests y sugerir parches automáticos antes del merge.
- Despliegue en hardware limitado: al cargar en 21,8 GiB, cabe en una única GPU profesional de 48 GB o en configuraciones consumer de gama alta con cuantización adicional, lo que facilita prototipos y entornos de desarrollo sin clúster.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | TWHX4 | Referencia (FP8 de Qwen / original) |
|---|---|---|---|
| MMLU (5-shot) | accuracy | 82,2 | 82,6 (FP8) / 82,4 (original) |
| MMLU-Pro (5-shot CoT, thinking off) | accuracy | 80,6 | 81,1 y 80,7 (FP8) |
| GPQA Diamond (cuatro pasadas) | accuracy | 87,2 | 87,2 (FP8) |
| AIME 2025 (ocho muestras) | accuracy | 96,7 | 95,4 (FP8); segunda pasada 93,8 frente a 96,3 |
| IFEval (prompt-level strict) | accuracy | 81,7 | 83,7 (FP8) |
| LiveCodeBench v6 | pass@1 | 69,7 | 72,0 (FP8) |
| BFCL v4 (500 tareas, tres pasadas) | accuracy | 71,3 | 71,2 (FP8) |
| Terminal-Bench 2.0 (80 de 89 tareas) | accuracy | 66,3 | 54 de 80 (FP8) |
| SWE-bench Verified (media de dos pasadas) | resolved | 73,2 | 380 y 375 de 500 (FP8) |
| DeepSWE v1.1 (113 tareas) | resolved | 48,7 | 61 de 113 (FP8) |

Comparación adicional aportada por el autor en una RTX PRO 6000 Blackwell: hechos inventados al redactar un documento, 4,4% en TWHX4 frente a 5,0% en el original; coincidencia de siguiente palabra con el original, 89,8%; recuperación de hechos ocultos hasta 1.040.384 tokens, 80 de 80 en ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,8 GiB cargado en una RTX PRO 6000 Blackwell según el autor; el peso en disco es de 45,36 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (validada por el autor), A100 80 GB, H100 80 GB, L40S 48 GB.
- Cabe en GPU consumer: sí en tarjetas de 24 GB o más si se aplica cuantización adicional; en 48 GB profesionales entra con margen amplio.
- Caché KV: 6.001.555 tokens al 90% de una RTX PRO 6000 Blackwell, frente a 1.624.264 del original.
- Memoria del servidor: 40,1 GiB en TWHX4 frente a 70,2 GiB del original.
- Opciones de despliegue: text-generation-inference (etiqueta oficial del repo), vLLM y llama.cpp no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | MMLU (5-shot) | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 113,65 GB | 82,4 | apache-2.0 | Referencia sin comprimir |
| Qwen FP8 release | 60,17 GB | 82,6 | apache-2.0 | Cuantización oficial de Qwen |
| Tileward TWX4 | 36,40 GB | 82,3 | apache-2.0 | Compresión más agresiva |
| Tileward TWFP4 (activaciones 4 bits) | 45,60 GB | 82,0 | apache-2.0 | Variante con activaciones de 4 bits |
| Tileward TWHX4 | 45,36 GB | 82,2 | apache-2.0 | Este modelo |

Frente a los tres builds de Tileward, TWHX4 ofrece el mejor equilibrio entre tamaño y MMLU, con un punto de ventaja sobre TWFP4 y solo 0,1 puntos por debajo de TWX4 pese a ocupar 9 GB más. Frente al FP8 oficial, iguala en MMLU, GPQA y BFCL, y cede en IFEval, LiveCodeBench y SWE-bench.

## Limitaciones y advertencias

- Pérdida medible en instrucciones y código: IFEval cae 2,0 puntos y LiveCodeBench v6 2,3 puntos frente al FP8 de Qwen.
- Caída en tareas de agente: SWE-bench Verified baja 2,3 puntos (única diferencia que el autor considera distinguible del azar) y DeepSWE pasa de 61 a 55 tareas resueltas.
- Resultados no verificados: todos los benchmarks están marcados como `verified: false` y proceden del propio autor.
- Riesgo de alucinación: el autor reporta un 4,4% de hechos inventados al redactar documentos, ligeramente mejor que el original pero no nulo.
- Idiomas soportados no documentados: la model card no detalla cobertura multilingüe, lo que impide garantizar calidad fuera del inglés.
- Formato de pesos no especificado: no se indica si se distribuye en safetensors, GGUF u otro formato, lo que complica la integración directa.
- Sin datos de latencia ni throughput: no hay mediciones publicadas de rendimiento en producción.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene revisar los términos del modelo base.
- Modelo recién publicado: cero descargas y un solo like en el momento de la ficha, sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TWX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4
- Variante TWFP4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4
- Artículo de investigación: https://tileward.com/research/a-smaller-qwen4-35b-a3b/
- Sitio del desarrollador: https://tileward.com
