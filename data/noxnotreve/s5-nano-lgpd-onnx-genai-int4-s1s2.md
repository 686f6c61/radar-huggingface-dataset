# NoxNotreve/S5-nano-LGPD-ONNX-genai-int4-S1S2

## Resumen

S5-nano-LGPD-ONNX-genai-int4-S1S2 es una compilación cuantizada a int4 y exportada a ONNX Runtime GenAI del modelo S5-nano de Maritaca AI, especializada en responder preguntas de tipo sí/no sobre el cumplimiento de la LGPD (Lei Geral de Proteção de Dados de Brasil). El autor de la adaptación es NoxNotreve, que parte del adaptador LoRA y las cabezas publicadas por eduardoworrel. El modelo resuelve una tarea muy concreta: dada una cláusula de política de privacidad y un requisito de transparencia, devuelve una decisión tipada (Sim/Não) con probabilidad y margen en un solo paso forward.

La relevancia de esta ficha está en su enfoque de "sistema dual": un cabezal de decisión (System 1) responde en una pasada y, solo cuando el margen es bajo, se escala a generación de texto (System 2) reutilizando el mismo prefill. El modelo corre íntegramente en el navegador mediante WebGPU y la librería s1s2, con un peso de descarga de 2,44 GB. Está entrenado únicamente con políticas brasileñas, aunque muestra transferencia zero-shot a GDPR y CCPA.

Arquitectura y tamaño exacto no se detallan en la información disponible; la model card solo indica que hereda las capas GatedDeltaNet del modelo base S5-nano. El contexto, la composición del dataset y los detalles de entrenamiento tampoco se especifican más allá de lo indicado en la sección de arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GatedDeltaNet (heredada de S5-nano); cabezal de decisión tipo pointer head sobre el modelo base |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (ONNX Runtime GenAI 0.19, grafo para WebGPU) |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai), manifiesto `manifest.pt.json`; repo de 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de maritaca-ai/S5-nano (Apache-2.0) y añade un cabezal de decisión entrenado con datos de la LGPD. La model card menciona que las capas GatedDeltaNet del modelo base no tienen kernel de CPU en el grafo ONNX exportado, por lo que la inferencia requiere WebGPU. El cabezal lee directamente las palabras de opción exactas con las que fue entrenado ("Sim" y "Não"); cualquier traducción o sinónimo altera el prompt y rompe la decisión.

El entrenamiento se realizó sobre el corpus Claudinha (CC BY 4.0) y datos sintéticos Kev (legacy_policy y compositional, generados con código Apache-2.0). La variante publicada como referencia es `lgpd_only`; existe otra variante `lgpd_only_k` (2 épocas, merge en fp32) que no fue evaluada en el conjunto de test retenido. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La idea de separar System 1 (decisión) y System 2 (generación condicionada al margen) proviene de CT0 de Alias Robotics y del paper Browser Immune System (arXiv 2611.15302).

## Capacidades

- Clasificación de texto binaria (Sim/Não) sobre pasajes de política de privacidad frente a un requisito de transparencia concreto.
- Decisión tipada en una sola pasada forward, con probabilidad y margen asociados.
- Escalado condicional a generación de texto (System 2) cuando el margen cae por debajo de un umbral calibrado por el usuario.
- Generación de texto libre en portugués e inglés (pipeline text-generation), incluyendo la cita de la frase que sustenta la decisión.
- Ejecución en navegador con WebGPU mediante la librería s1s2 (JavaScript/TypeScript).
- Transferencia zero-shot a marcos regulatorios en inglés (GDPR y CCPA), sin entrenamiento específico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría automatizada de políticas de privacidad: dado un documento y una lista de requisitos de transparencia, el modelo devuelve para cada requisito una decisión Sim/Não con confianza, lo que permite triar cláusulas que requieren revisión humana.
- Revisión previa al despliegue en el navegador: al ejecutarse en WebGPU, permite analizar textos de política sin enviar datos a un servidor, útil en entornos con restricciones de residencia de datos.
- Enrutado con escalado selectivo: usar el margen de la decisión para derivar solo los casos ambiguos a un modelo mayor o a un revisor humano, reduciendo coste computacional.
- Extracción de evidencia: cuando la decisión es "Sim", invocar la generación (System 2) para citar la frase exacta que justifica la respuesta, lo que facilita la trazabilidad en informes de cumplimiento.
- Formación y concienciación: construir herramientas interactivas que muestren, cláusula a cláusula, si una política cubre los requisitos de la LGPD.
- Evaluación comparativa de marcos regulatorios: aprovechar la transferencia zero-shot a GDPR y CCPA para explorar similitudes entre regímenes, siempre con validación humana.
- Prototipado rápido en front-end: integrar el modelo vía `@s1s2/web` en aplicaciones web existentes sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados en conjunto de test retenido, balanced accuracy del cabezal pointer, pesos bf16 de la variante `lgpd_only`:

| Conjunto de test | Balanced accuracy (%) |
|---|---|
| LGPD (portugués), n = 802 | 81,2 |
| GDPR (inglés, zero-shot), n = 558 | 83,3 |
| CCPA (inglés, zero-shot), n = 420 | 81,0 |

Registros de fidelidad (n = 1.112 preguntas de desarrollo, Chrome con WebGPU sobre Apple M2 Pro, frente al modelo bf16 en GPU de servidor):

| Modo de lectura | Coincidencia de decisión (%) | Intervalo 95 % |
|---|---|---|
| Cabezal | 94,2 | 92,6 – 95,4 |
| Logits | 94,7 | no disponible |

La model card indica que esta build int4 no tiene medición en navegador propia; los registros de fidelidad corresponden a elementos de desarrollo, no al test retenido.

## Requisitos de hardware

- Descarga de pesos: 2,44 GB (int4 ONNX).
- Inferencia exclusivamente en WebGPU: el grafo no incluye kernel de CPU para las capas GatedDeltaNet.
- GPU de consumo: probado en Apple M2 Pro; se espera funcionamiento en GPUs con soporte WebGPU (por ejemplo, arquitecturas Apple Silicon recientes y GPUs AMD/NVIDIA con drivers compatibles), aunque no se documentan otras configuraciones.
- GPUs de servidor: no aplica para esta build, orientada a navegador; el modelo bf16 de referencia se ejecuta en GPU de servidor.
- Despliegue: ONNX Runtime GenAI 0.19 y la librería s1s2 (`@s1s2/web`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para esta build int4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S5-nano-LGPD-ONNX-genai-int4-S1S2 | no disponible | no disponible | Clasificación LGPD Sim/Não + generación | CC BY 4.0 | Hugging Face, navegador |
| maritaca-ai/S5-nano (base) | no disponible | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| eduardoworrel/S5-nano-LGPD-LoRA (adaptador PyTorch) | no disponible | no disponible | Clasificación LGPD | no disponible | Hugging Face |
| aliasrobotics/alias3-web (precursor) | no disponible | no disponible | Clasificación de seguridad en navegador | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El cabezal solo funciona con las palabras de opción exactas "Sim" y "Não"; traducciones o sinónimos rompen la decisión.
- Entrenado exclusivamente con políticas brasileñas (LGPD); GDPR y CCPA se evalúan en zero-shot y no deben tratarse como validados.
- El modelo indica si un pasaje aborda un requisito, no si una política cumple la ley; no constituye asesoramiento legal.
- Requiere WebGPU; no hay kernel de CPU para las capas GatedDeltaNet en esta build.
- No hay medición de rendimiento en navegador para esta cuantización int4 concreta.
- Riesgo de alucinación inherente a la generación de texto del System 2; las citas deben verificarse.
- Sesgos potenciales derivados del corpus Claudinha y de los datos sintéticos Kev, no documentados en la model card.
- La licencia CC BY 4.0 exige atribución; el modelo base Apache-2.0 y los datos Kev mantienen su propia atribución.
- La variante `lgpd_only_k` no fue evaluada en el test retenido; no debe usarse como referencia de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoxNotreve/S5-nano-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Adaptador LoRA y cabezas PyTorch: https://huggingface.co/eduardoworrel/S5-nano-LGPD-LoRA
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Corpus Claudinha: https://zenodo.org/records/13371639
- Código Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
