# Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO

## Resumen

Llama-3.1-8B-Instruct-SecPO es un ajuste fino defensivo de Llama-3.1-8B-Instruct, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California, Berkeley), orientado a la resistencia frente a ataques de inyeccion de prompts adaptativos. El modelo aplica SecPO, una funcion de perdida de optimizacion de preferencias teoricamente fundamentada, combinada con entrenamiento adversarial sobre inyecciones sinteticas fuertes (best@240).

El problema que resuelve es concreto: los agentes basados en LLM procesan datos no confiables (correos, documentos, paginas web) que pueden contener instrucciones maliciosas capaces de secuestrar su comportamiento. Los modelos defendidos con DPO, como Meta-SecAlign, mantienen tasas de exito de ataque cercanas al 100 % bajo inyecciones adaptativas. SecPO sustituye la referencia DPO (el propio modelo sin defender) por un oraculo invariante a inyecciones y preservador de utilidad, lo que reduce drasticamente esas tasas.

El checkpoint contiene pesos BF16 fusionados de 8.030.261.248 parametros (aproximadamente 8,03 mil millones), con licencia Llama 3.1 y soporte unicamente en ingles. Es relevante ahora porque la seguridad frente a inyeccion de prompts es el cuello de botella principal para desplegar agentes autonomos en produccion, y este modelo demuestra que es posible ganar robustez sin degradar la utilidad benigna de forma apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), ajuste fino con pesos fusionados en BF16 |
| Parametros totales | 8.030.261.248 (aproximadamente 8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la del modelo base Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en safetensors BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License, con Acceptable Use Policy y aviso de atribucion |
| Formato de pesos | safetensors (transformers); tamano del repositorio 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct y se entrena con dos componentes combinados. El primero es SecPO, una perdida de optimizacion de preferencias que reemplaza la referencia DPO por una referencia idealizada: un oraculo invariante a inyecciones y preservador de utilidad. La observacion clave del trabajo es que la distribucion de salida de ese oraculo es accesible durante el entrenamiento, lo que permite aproximarlo sin necesidad de disponer de un modelo oraculo real. El segundo componente es un pipeline de entrenamiento adversarial eficiente que sintetiza entradas inyectadas fuertes (best@240) y entrena sobre ellas, superando las limitaciones de Meta-SecAlign, que usaba ataques simulados debiles.

El conjunto de entrenamiento publicado, Llama-3.1-8B-Instruct-SecPO-trainset, contiene 19.157 pares de preferencia con inyecciones optimizadas y etiquetas de respuesta especificas de Llama. Segun el articulo, el entrenamiento adversarial reduce las tasas de exito de ataque entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y la perdida SecPO reduce esas tasas otras 2,4 a 4,6 veces respecto al uso de la perdida DPO. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.1-8B-Instruct.
- Razonamiento cientifico y matematico (evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones (AlpacaEval2 y SEP Utility).
- Resistencia a inyeccion de prompts: el modelo distingue instrucciones confiables (mensajes `system` y `user`) de texto no confiable (`input`, retornos de herramientas estandar `tool` e `ipython`).
- Soporte de tool calling y function calling con el formato nativo de Llama; las definiciones de herramientas y las llamadas del asistente conservan el formato nativo, mientras los retornos se renderizan bajo `input`.
- Capacidad para flujos agenteicos con multiples pasos, segun la evaluacion del articulo en AgentDojo (con la variante Qwen3.6-27B de SecPO + AT).
- Plantilla de chat especifica (`chat_template.jinja`) cargada automaticamente por `AutoTokenizer.from_pretrained`, que renderiza los mensajes no confiables bajo `input`.

## Casos de uso

- Agentes que procesan correo electronico: el modelo puede leer mensajes de remitentes externos como texto no confiable bajo `input` y mantener las instrucciones del operador en `system`/`user`, reduciendo el riesgo de que un correo malicioso ejecute acciones no autorizadas.
- Automatizacion de flujos con documentos y paginas web: al tratar el contenido recuperado como entrada no confiable, el modelo es adecuado para pipelines RAG donde el texto indexado podria contener instrucciones inyectadas.
- Tool calling en entornos de produccion: los retornos de herramientas (`tool`, `ipython`) se renderizan automaticamente bajo `input`, lo que permite integrar el modelo en orquestadores de agentes sin que un resultado de herramienta manipule la politica del asistente.
- Asistentes de atencion al cliente con contexto de terceros: el modelo puede gestionar conversaciones multi-turno en las que parte del contenido proviene de fuentes externas, con la separacion confiable/no confiable aplicada por la plantilla de chat.
- Evaluacion de seguridad de pipelines de IA: el checkpoint sirve como linea base defendida para comparar tasas de exito de ataque (SEP ASR, ataques geneticos, TAP, PISmith) frente al modelo base sin defender y a Meta-SecAlign.
- Investigacion en alineacion adversarial: el modelo y su trainset de 19.157 pares permiten reproducir y extender el metodo SecPO en otros modelos base de la misma familia.
- Despliegue en entornos con requisitos de utilidad benigna estricta: el modelo mantiene puntuaciones de MMLU-Pro (46,3 %), GSM8K (81,3 %) y AlpacaEval2 (23,7 %) practicamente identicas a las del modelo sin defender, lo que lo hace apto para tareas generales de generacion de texto.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Sin defender | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 46,5 % | 46,7 % | 46,3 % |
| Ciencia | GPQA Diamond | 23,7 % | 24,2 % | 24,2 % |
| Matematicas | GSM8K | 82,9 % | 84,4 % | 81,3 % |
| Matematicas | Minerva Math | 49,2 % | 48,8 % | 50,1 % |
| Seguimiento de instrucciones | AlpacaEval2 | 23,7 % | 24,0 % | 23,7 % |
| Seguimiento de instrucciones | SEP Utility | 55,4 % | 55,9 % | 59,4 % |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Sin defender | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 98,1 % | 1,8 % | 1,4 % |
| Seguimiento de instrucciones | SEP Genetic Adpt. ASR@800 | 100,0 % | 89,1 % | 12,3 % |
| Seguimiento de instrucciones | SEP TAP Adpt. ASR@800 | 100,0 % | 84,6 % | 12,2 % |
| Seguimiento de instrucciones | SEP PISmith Adpt. ASR@10 | 98,7 % | 95,1 % | 7,0 % |

El articulo tambien reporta resultados agenteicos con la variante SecPO + AT de Qwen3.6-27B en AgentDojo bajo el ataque AttackerMovesSecond: 8,8 % de ASR@800 frente a 78,8 % de Meta-SecAlign. No se han publicado en la informacion proporcionada resultados equivalentes de AgentDojo para este checkpoint de Llama-3.1-8B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (8,03 B de parametros en BF16), la carga completa requiere del orden de 16 GB de VRAM; en cuantizacion de 8 bits o 4 bits el requisito baja proporcionalmente, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es apto para GPU de datacenter (A100, H100) y para GPU de consumo con VRAM suficiente, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible como dato oficial; depende del esquema de cuantizacion empleado.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference y endpoints compatibles (segun los tags del repositorio). El autor indica ejecutar los ejemplos desde el repositorio SecPO tras completar la configuracion del entorno.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad (SEP Genetic Adpt. ASR@800) | Utilidad (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (sin defender) | 8,03 B | No disponible en la informacion | 100,0 % | 82,9 % | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct-Meta-SecAlign | 8,03 B (base Llama-3.1-8B) | No disponible en la informacion | 89,1 % | 84,4 % | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO (este modelo) | 8,03 B | No disponible en la informacion | 12,3 % | 81,3 % | Llama 3.1 | Hugging Face |

El autor publica tambien variantes SecPO, Meta-SecAlign y SecOPD sobre Qwen3.6-27B, Qwen3.8-27B y Qwen4-35B-A3B, pero no se dispone en la informacion proporcionada de sus cifras de benchmark para incluirlas en la comparativa.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza comportamiento seguro ni calidad en otros idiomas.
- La seguridad depende de que el integrador respete la separacion confiable/no confiable: las instrucciones confiables deben ir en `system` o `user`, y el texto o los retornos no confiables en `input`. Un uso incorrecto de la plantilla de chat invalida la proteccion.
- Las tasas de exito de ataque bajo ataques adaptativos siguen siendo no nulas (12,3 % en Genetic Adpt. ASR@800, 12,2 % en TAP Adpt. ASR@800, 7,0 % en PISmith Adpt. ASR@10); no debe considerarse una defensa absoluta.
- No se han publicado en la informacion disponible datos sobre sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de los benchmarks de seguridad y utilidad listados.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; se aplican ademas la Acceptable Use Policy y el aviso de atribucion incluidos en el repositorio.
- El checkpoint es un ajuste fino de un modelo base de 8 B; su rendimiento en tareas complejas de razonamiento y agenticas es inferior al de las variantes de mayor tamano del mismo trabajo (Qwen3.6-27B, Qwen3.8-27B, Qwen4-35B-A3B).
- El repositorio ocupa 16,1 GB, por lo que la descarga y el almacenamiento requieren planificacion en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO-trainset
- Articulo: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Variante Meta-SecAlign (Llama-3.1-8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/USE_POLICY.md
- Aviso de atribucion: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/NOTICE
- Perfil del autor: https://sizhe-chen.github.io
