# vardoon/llama-3.2-3b-legal-id-merged

## Resumen

`vardoon/llama-3.2-3b-legal-id-merged` es un ajuste fino (fine-tune) del modelo Llama 3.2 3B Instruct de Meta, realizado por el usuario vardoon y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.2-3B-Instruct-bnb-4bit`) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permite un entrenamiento aproximadamente 2 veces más rápido. El nombre del repositorio sugiere un ajuste orientado al dominio legal en indonesio ("legal-id"), aunque la model card no documenta el corpus de entrenamiento ni confirma esa especialización.

Se trata de un modelo denso de 3.212.749.824 parámetros (unos 3,2 mil millones), con arquitectura transformer decoder-only propia de la familia Llama 3.2, y un tamaño de repositorio de 6,4 GB en formato safetensors. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es limitada: se trata de un ajuste comunitario con cero descargas y cero "likes" en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Resulta útil como ejemplo de flujo de trabajo de fine-tuning con Unsloth sobre Llama 3.2 3B, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), denso |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | el modelo base de partida estaba en 4 bits (bnb-4bit); el repo publicado contiene pesos safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | en (declarado en la model card); el nombre del repo sugiere indonesio, pero no se confirma |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3,2 mil millones de parámetros. Se ha obtenido mediante ajuste fino supervisado (SFT) del checkpoint `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, que es una versión cuantizada en 4 bits del Llama 3.2 3B Instruct original de Meta. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor en la model card.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO adicionales, ni innovaciones técnicas específicas más allá del uso de Unsloth para acelerar el entrenamiento. El sufijo "merged" del nombre indica que los adaptadores se han fusionado con los pesos base, pero no se aportan detalles sobre la configuración del LoRA ni los hiperparámetros.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y matemáticas a nivel de un modelo de 3B (capacidad limitada en comparación con modelos mayores).
- Soporte de conversación multi-turno mediante plantilla de chat de Llama 3.2.
- Posible especialización en dominio legal en indonesio según el nombre del repositorio, aunque no verificada ni documentada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Prototipado de asistentes legales en indonesio: el nombre del repositorio sugiere un ajuste orientado a este dominio; podría emplearse para generar borradores de textos legales, aunque requeriría validación rigurosa por parte de expertos.
- Experimentación con fine-tuning sobre Llama 3.2 3B: sirve como referencia de flujo de trabajo con Unsloth y TRL para desarrolladores que quieran replicar el proceso.
- Generación de texto en inglés en entornos de bajo recursos: al ser un modelo de 3,2B, puede ejecutarse en GPU de consumo y usarse para tareas de resumen o redacción sencilla.
- Chatbot de propósito general en inglés: aprovecha la plantilla conversacional de Llama 3.2 para diálogos multi-turno.
- Evaluación comparativa de ajustes comunitarios: útil como caso de estudio en investigación sobre calidad de fine-tunes publicados sin documentación.
- Base para nuevos ajustes: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para fine-tunes posteriores en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización 4 bits (GGUF Q4): alrededor de 2-3 GB, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para fp16; A100 o H100 para despliegues con mayor throughput o contextos largos.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF), dado que el repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vardoon/llama-3.2-3b-legal-id-merged | 3,2B | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3,2B | 128k tokens | apache-2.0 (derivado) | Hugging Face, muy usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | apache-2.0 | Hugging Face, ampliamente usado |

El modelo comparado más directo es el Llama 3.2 3B Instruct original de Meta, del que este es un ajuste fino. Frente a él, el modelo de vardoon no aporta documentación de mejoras medibles y carece de tracción en la comunidad. Qwen2.5-3B-Instruct es una alternativa de tamaño similar con licencia Apache 2.0 y buen soporte multilingüe.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos y calidad.
- Riesgo elevado de alucinación, inherente a los modelos de 3B y agravado por la falta de evaluación publicada.
- El nombre sugiere especialización legal en indonesio, pero la model card declara únicamente inglés; existe ambigüedad sobre el alcance real del ajuste.
- No se recomienda su uso en producción sin una evaluación exhaustiva propia, dado que no hay benchmarks ni métricas de calidad.
- Aunque la licencia es Apache 2.0, conviene verificar la compatibilidad con la licencia del modelo base Llama 3.2 de Meta en caso de uso comercial.
- Cero descargas y cero interacciones en Hugging Face: no hay evidencia de uso ni validación por parte de la comunidad.
- Posible degradación respecto al modelo base si el ajuste se realizó con un dataset pequeño o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vardoon/llama-3.2-3b-legal-id-merged
- Modelo base (Unsloth): https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
