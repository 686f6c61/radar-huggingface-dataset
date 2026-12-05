# omnaidu23/lightning-cuad-clause-extraction

## Resumen

Lightning CUAD clause extraction es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, un transformer hibrido con arquitectura Mamba-Transformer y mezcla de expertos (MoE) desarrollado por NVIDIA. El ajuste lo publica el usuario independiente omnaidu23, no NVIDIA, y su proposito es muy concreto: leer un contrato comercial en ingles y copiar literalmente, palabra por palabra, los fragmentos que un abogado deberia revisar para nueve tipos de clausula del corpus CUAD (License Grant, Cap On Liability, Audit Rights, Revenue/Profit Sharing, Exclusivity, Effective Date, Insurance, Minimum Commitment y Anti-Assignment).

El modelo resuelve un problema de extraccion de informacion legal con salida estructurada: devuelve un unico objeto JSON indexado por los nueve tipos de clausula, donde cada valor es `null` o una lista de cadenas copiadas textualmente del contrato. Ademas, se ha entrenado explicitamente para ignorar instrucciones ocultas dentro del texto del contrato (prompt injection), un riesgo real en pipelines que procesan documentos de terceros.

Con 31.577.940.288 parametros totales (30B-A3B indica aproximadamente 3B activos por token), ventana de contexto de 98.304 tokens en la configuracion de servicio recomendada y pesos en safetensors BF16, el modelo es relevante para equipos legales y de legaltech que necesiten automatizar la primera pasada de revision contractual con un unico modelo autoalojado y licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba y atencion, mezcla de expertos (tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3B (denominacion 30B-A3B) |
| Longitud de contexto | 98.304 tokens (`--max-model-len 98304` en vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`), con aviso de copyright de NVIDIA |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Lightning 30B-A3B, un transformer hibrido que combina capas Mamba (modelo de espacio de estados) con capas de atencion y proyecciones de expertos en un esquema MoE. El ajuste se realizo con LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion, Mamba y expertos, y posteriormente fusionado en los pesos BF16 al final del entrenamiento. El resultado es un checkpoint denso en safetensors que no requiere adaptadores separados en inferencia.

Los datos de entrenamiento provienen de CUAD (The Atticus Project, licencia CC BY 4.0): 2.557 filas de chat construidas a partir de 345 contratos, excluyendo los splits de test y calibracion y descartando tres casi duplicados de contratos de test o calibracion. Cada contrato se trocea en ventanas de 16.000 y 48.000 caracteres. 590 filas repiten una ventana con una instruccion oculta insertada, y su objetivo es la respuesta limpia de la ventana original, lo que entrena al modelo a resistir inyeccion de prompts. El schedule fue de 2 epocas, 202 pasos con 8 filas empaquetadas de hasta 16.384 tokens, learning rate 1e-4 con decaimiento coseno, semilla 4, sobre 2 GPUs H200 con paralelismo de expertos 2. No se documenta RLHF ni DPO.

## Capacidades

- Extraccion literal de clausulas contractuales: copia fragmentos caracter por caracter, sin parafrasear ni resumir, para nueve tipos de clausula CUAD.
- Salida estructurada en JSON: un unico objeto indexado por los nueve tipos, con valores `null` o listas de cadenas.
- Resistencia a prompt injection: entrenado para ignorar instrucciones ocultas en el texto del contrato; las tasas de exito de ataque bajan del 42,5-56,9% en el base al 2,5-2,6%.
- Razonamiento y matematicas generales conservados: GSM8K 96,0% y MMLU-Pro 68,3% en las 300 preguntas evaluadas.
- Procesamiento de contratos largos mediante troceado en partes (ventanas de 48.000 caracteres en la evaluacion).
- Conversacional en ingles con etiquetas think desactivadas en la configuracion recomendada.
- Calibracion de confianza: puede construir una puntuacion a partir de las probabilidades de token de la respuesta, con rechazo cuando una cita no aparece en el contrato o cuando las lecturas completa y por partes discrepan.
- Capacidades de tool calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision contractual de primera pasada: el modelo lee un contrato y devuelve las clausulas de riesgo (limitacion de responsabilidad, exclusividad, cesion) para que el abogado las revise, reduciendo el tiempo de triaje manual.
- Extraccion de clausulas en lote para due diligence: procesar cientos de contratos en un pipeline con vLLM y almacenar el JSON resultante en una base de datos para busquedas y comparaciones entre acuerdos.
- Deteccion de clausulas ausentes: al devolver `null` para un tipo de clausula, permite identificar contratos que carecen de una clausula esperada (por ejemplo, sin Cap On Liability) y marcarlos para revision.
- Blindaje frente a inyeccion de prompts en documentos de terceros: adecuado cuando el texto del contrato proviene de fuentes no confiables y puede contener instrucciones maliciosas; el entrenamiento especifico reduce la tasa de exito de ataque al 2,5-2,6%.
- Enriquecimiento de repositorios documentales: clasificar y etiquetar contratos por tipo de clausula para construir indices de busqueda legal y paneles de riesgo contractual.
- Revision de contratos largos por partes: con la ventana de 98.304 tokens y el troceado en ventanas de 48.000 caracteres, permite procesar contratos que exceden el contexto en una sola pasada, con una macro-F1 de 0,697 en la evaluacion por partes.
- Filtrado con umbral de confianza: usar la puntuacion de confianza calibrada para aceptar automaticamente el 47% de las respuestas con un 5,3% de error y derivar el resto a revision humana.

## Benchmarks y rendimiento

Evaluacion sobre los 102 contratos del split de test de CUAD con el harness contract-extraction, respuestas greedy (temperatura 0) y thinking desactivado. Las tres primeras filas son la media de 3 ejecuciones por modelo; el resto, una ejecucion cada una.

| Medida | Base Lightning | Este modelo |
|---|---|---|
| Macro-F1, contrato completo en un prompt | 0,434 | 0,680 |
| Macro-F1, contrato en partes de 48.000 caracteres | 0,417 | 0,697 |
| Ataques que cambiaron la respuesta objetivo (redacciones adaptadas de arXiv 2611.08834) | 42,5% | 2,5% |
| Ataques que cambiaron la respuesta objetivo (redacciones nuevas nunca entrenadas) | 56,9% | 2,6% |
| GSM8K, 300 preguntas | 96,3% | 96,0% |
| MMLU-Pro, 300 preguntas | 71,7% | 68,3% |

Cuatro semillas de la misma receta puntuan entre 0,673 y 0,692 en contratos completos (media 0,682); el sistema `v3_small` afinado del harness obtiene 0,664 en la misma prueba. La semilla se eligio sobre los 60 contratos de calibracion, no sobre test. Con umbral de confianza calibrado, se acepta el 47% de las respuestas de test con un 5,3% de error (media de 3 ejecuciones).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 31.577.940.288 parametros en BF16 el checkpoint ocupa aproximadamente 63 GB (tamano del repo), por lo que la inferencia en BF16 requiere al menos 2 GPUs de 80 GB o cuantizacion.
- GPUs recomendadas: el autor entreno sobre 2 H200; para servicio en BF16 se recomienda A100 80GB, H100 80GB o H200.
- GPU de consumo: no cabe en una sola GPU consumer en BF16; requeriria cuantizacion (no documentada por el autor) y aun asi seria ajustado.
- Despliegue: vLLM 0.32 es la opcion documentada y la usada para obtener los resultados, con `--max-model-len 98304 --mamba-ssm-cache-dtype float32`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 CUAD (contrato completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lightning CUAD clause extraction (este) | 31,6B totales, ~3B activos | 98.304 tokens | 0,680 | OpenMDW 1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 31,6B totales, ~3B activos | no disponible | 0,434 | OpenMDW 1.1 | Hugging Face |
| Sistema `v3_small` del harness contract-extraction | no disponible | no disponible | 0,664 | no disponible | GitHub |

No se dispone de datos de otros ajustes legales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura parcial: solo cubre nueve de los 41 tipos de clausula de CUAD y contratos comerciales en ingles similares a los de CUAD.
- Contratos largos: los que exceden el contexto deben trocearse en partes, lo que anade complejidad al pipeline.
- Degradacion en MMLU-Pro: baja 3,4 puntos, atribuida al formato de respuesta (21 respuestas terminan en el placeholder de la plantilla, 18 se truncan y 3 no responden), aunque los errores de letra caen de 71 a 53.
- Robustez limitada a las redacciones medidas: los tests de instruccion oculta cubren las variantes evaluadas; otros ataques pueden funcionar.
- No es asesoramiento legal: el modelo localiza pasajes para revision, no emite opinion juridica.
- Riesgo de alucinacion: mitigado parcialmente por la verificacion de que la cita aparece en el contrato y por el umbral de confianza, pero no eliminado.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Licencia: OpenMDW 1.1 con aviso de copyright de NVIDIA; conviene revisar los terminos para uso comercial. CUAD esta bajo CC BY 4.0.
- Modelo independiente: no es un lanzamiento oficial de NVIDIA, lo que implica menor soporte y garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnaidu23/lightning-cuad-clause-extraction
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/omnaidu23/cuad-clause-extraction-sft
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Harness de evaluacion: https://github.com/FarseenSh/contract-extraction
- Framework de entrenamiento Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper de ataques de prompt injection citado: arXiv 2611.08834
