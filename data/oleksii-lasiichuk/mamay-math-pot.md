# Oleksii-Lasiichuk/mamay-math-pot

## Resumen

mamay-math-pot es un ajuste fino (fine-tuning) mediante LoRA/QLoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, que a su vez deriva de la familia Gemma 3 de Google. Lo desarrolla Oleksii-Lasiichuk y está orientado a tareas de matemáticas con la técnica program-of-thought (PoT), es decir, la generación de programas o pasos ejecutables como apoyo al razonamiento matemático. El modelo se distribuye a través de Hugging Face con la librería transformers y pesos en formato safetensors.

El modelo hereda la arquitectura transformer de Gemma 3 en su variante de 4B parámetros, con el ajuste realizado con Unsloth y la librería TRL de Hugging Face. La model card es muy escasa: no detalla el dataset de entrenamiento, el número de tokens utilizados, ni los hiperparámetros del ajuste LoRA. La información disponible indica que el idioma declarado en la model card es el ucraniano (uk), aunque las etiquetas del repositorio en Hugging Face indican inglés (en), lo que constituye una discrepancia relevante.

La relevancia del modelo radica en su especialización en matemáticas con program-of-thought sobre una base multilingüe como MamayLM-Gemma-3-4B-IT, un modelo entrenado específicamente para ucraniano y otras lenguas eslavas. Sin embargo, el escaso detalle técnico publicado y el reducido número de descargas (50) limitan su evaluación rigurosa para uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, 4B), ajuste LoRA/QLoRA |
| Parametros totales | 4B (según el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ajuste se realizó con QLoRA, pero no se especifican cuantizaciones publicadas) |
| Idiomas soportados | ucraniano (uk) según la model card; inglés (en) según las etiquetas del repositorio |
| Licencia | gemma (según el repositorio); la model card menciona apache-2.0, lo que constituye una discrepancia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA/QLoRA sobre INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 de Google con 4B parámetros. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según la model card. La técnica de entrenamiento apunta a program-of-thought (PoT), una variante de razonamiento matemático en la que el modelo intercala código ejecutable con el razonamiento en lenguaje natural.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de LoRA/QLoRA y Unsloth para acelerar el entrenamiento. La model card es un texto mínimo de plantilla de Unsloth sin secciones de entrenamiento, evaluación o uso.

## Capacidades

- Generación de texto conversacional, heredada de la base MamayLM-Gemma-3-4B-IT.
- Razonamiento matemático con program-of-thought: generación de programas como apoyo al cálculo.
- Soporte multilingüe limitado: la model card declara ucraniano; las etiquetas indican inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio PoT.
- No se documenta visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Resolución asistida de problemas matemáticos en ucraniano: el modelo puede generar pasos de razonamiento con código intercalado para problemas de álgebra y aritmética, aprovechando su especialización en PoT y su base entrenada para ucraniano.
- Generación de scripts de cálculo en entornos educativos: útil para producir ejemplos ejecutables en Python que acompañen explicaciones matemáticas en materiales docentes.
- Prototipado de tutores matemáticos: integrable en aplicaciones de aprendizaje que necesiten descomponer problemas en pasos verificables mediante código.
- Investigación sobre program-of-thought: sirve como punto de partida para experimentos de ajuste fino con LoRA sobre bases Gemma 3 de 4B en tareas matemáticas.
- Evaluación comparativa de ajustes LoRA: su reducido tamaño permite desplegarlo en una sola GPU consumer para pruebas de calidad frente a la base sin ajustar.
- Generación de datasets sintéticos matemáticos: puede producir pares problema-solución con trazas de código para aumentar corpus de entrenamiento, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un transformer de 4B en FP16 se requieren aproximadamente 8-10 GB, y en cuantización de 4 bits alrededor de 3-4 GB, aunque estas cifras son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 o A100 permitirían inferencia en FP16 sin problemas.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8 GB o más en cuantización de 4 bits, aunque no está verificado.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mamay-math-pot | 4B (base) | no disponible | gemma (discrepancia con apache-2.0 en la model card) | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | gemma | Hugging Face |
| Gemma 3 4B IT (Google) | 4B | no disponible | gemma | Hugging Face |
| Qwen2.5-Math-7B | 7B | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para mamay-math-pot, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card es una plantilla mínima sin información sobre dataset, evaluación ni uso previsto.
- Discrepancia de licencia: el repositorio declara licencia gemma, mientras que la model card menciona apache-2.0; debe verificarse antes de cualquier uso comercial.
- Discrepancia de idioma: la model card declara ucraniano y las etiquetas del repositorio indican inglés.
- Riesgo de alucinación en razonamiento matemático: sin benchmarks publicados no puede confirmarse la fiabilidad de los pasos generados.
- El ajuste LoRA puede degradar capacidades generales de la base, especialmente fuera del dominio matemático.
- Sin datos sobre sesgos, restricciones de contexto o comportamiento en producción.
- El número de descargas (50) y la ausencia de likes sugieren una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Oleksii-Lasiichuk/mamay-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
