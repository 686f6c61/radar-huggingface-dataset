# ShreyaGupta12/civicguide-multi

## Resumen

CivicGuide-Multi es un ajuste fino (fine-tuning) por LoRA del modelo Qwen/Qwen3-0.6B, desarrollado por ShreyaGupta12, concebido como un prototipo de asistente multilingue con anclaje documental (document-grounded) para explicar instrucciones de servicios publicos ficticios. Resuelve un problema acotado: responder preguntas sobre un documento que se suministra explicitamente en el prompt, sin pretender ser una fuente autoritativa de normativa real. Su relevancia radica en que demuestra un flujo completo de ajuste supervisado de bajo coste (una epoca, LoRA rango 8) sobre un modelo pequeno de 0,6B parametros, ejecutado en hardware de consumo con graficos Intel Arc y PyTorch XPU.

El modelo hereda la arquitectura Qwen3 del modelo base y se distribuye en formato safetensors con pesos fusionados en float32, junto con el adaptador LoRA separado. Soporta tres idiomas: ingles, hindi y espanol. El repositorio ocupa 2,4 GB y acumula 48 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y un estado claramente experimental.

Es importante senalar que la model card declara explicitamente que no se ha ejecutado la evaluacion sobre el split de test de desarrollo y que no se conoce ningun rendimiento del modelo. Se trata, por tanto, de un prototipo de comportamiento sintetico, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3) |
| Parametros totales | 596.049.920 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max sequence length de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | en, hi, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en float32) y adaptador LoRA separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (licencia Apache-2.0), elegido por su huella reducida y su soporte multilingue. Sobre esa base se aplico un ajuste fino supervisado con LoRA de una sola epoca, con rango 8, alpha 16, dropout 0,05, tasa de aprendizaje 1e-4, tamano de lote efectivo 8 y longitud maxima de secuencia de 512 tokens. Se utilizo la funcion de perdida causal estandar del modelo para evitar una perdida fusionada de TRL incompatible con Arc. El entrenamiento se ejecuto el 2026-12-19 en un sistema local Windows con graficos Intel Arc mediante PyTorch XPU, durante 138 pasos de optimizador, con una perdida de entrenamiento de 1,604 y una perdida de validacion de 0,009132.

El dataset es el CivicGuide-Multi synthetic instruction dataset, version 0.1.0, generado localmente a partir de plantillas ficticias mediante el script `data/build_dataset.py`. No fue producido por Adaptive Data y, segun el autor, requiere revision humana. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion practica destacable es el propio flujo de entrenamiento de bajo coste sobre hardware de consumo, no una innovacion arquitectonica.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y espanol.
- Respuesta a preguntas ancladas a un documento proporcionado en el prompt (document-grounded QA).
- Explicacion de instrucciones de servicios publicos ficticios.
- Soporte de conversacion multi-turno (el pipeline declarado es text-generation con tag conversational).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio, modo thinking ni etiquetas think.
- No se documentan capacidades de generacion de codigo o matematicas.

## Casos de uso

- Asistente de explicacion de tramites ficticios en prototipos: el modelo responde preguntas sobre un documento de instrucciones incluido en el prompt, adecuado para validar el concepto de QA anclado a documentacion antes de invertir en modelos mayores.
- Demostracion academica de fine-tuning LoRA de bajo coste: sirve como ejemplo reproducible de ajuste supervisado de un modelo de 0,6B en hardware de consumo (Intel Arc con PyTorch XPU), util en cursos y talleres.
- Evaluacion de pipelines multilingues en tres idiomas: permite probar flujos de inferencia en ingles, hindi y espanol con un unico checkpoint pequeno, adecuado para validar la infraestructura antes de escalar a modelos mayores.
- Banco de pruebas de anclaje documental: al estar disenado para responder solo sobre el documento del prompt, puede usarse para experimentar con tecnicas de mitigacion de alucinacion y con prompts de presion para adivinar ("pressure-to-guess prompts"), que la model card senala como no cubiertos.
- Prototipo de interfaz conversacional para servicios ciudadanos: encaja en demos internas donde el coste de inferencia debe ser minimo y no se requiere exactitud normativa real, dado su tamano de 0,6B parametros.
- Generacion de datos sinteticos de entrenamiento: el propio dataset se genero con plantillas reutilizables; el modelo puede servir como base para experimentar con generacion de ejemplos adicionales en los tres idiomas soportados.
- Investigacion sobre sesgos y calidad de datos sinteticos: al conocerse que el dataset proviene de plantillas y que el test set comparte estructura con el entrenamiento, es un caso de estudio util para analizar sobreajuste a plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el split de test de desarrollo (216 filas) no se ha ejecutado, que no debe reportarse la cobertura del dataset como rendimiento del modelo y que se deben anadir resultados por idioma, clase de respondibilidad y tipo de documento tras la evaluacion y la revision humana. Tampoco se reportan metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 596 millones de parametros en float32 los pesos ocupan aproximadamente 2,4 GB, por lo que en float32 se necesitarian del orden de 3 a 4 GB de VRAM contando activaciones y cache KV para contextos cortos.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en un sistema local Windows con graficos Intel Arc mediante PyTorch XPU.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,6B), aunque no se documentan pruebas concretas en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: no se documentan; el pipeline declarado es text-generation con pesos safetensors, compatible con frameworks estandar de transformers, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CivicGuide-Multi (este modelo) | 596 M | no disponible (entrenado con 512 tokens) | no disponible | Apache-2.0 | Hugging Face, 48 descargas |
| Qwen/Qwen3-0.6B (base) | ~0,6 B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Alternativas de ~0,5-1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base Qwen3-0.6B, del que hereda arquitectura y licencia. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El dataset es sintetico y generado a partir de plantillas reutilizables; el test set de desarrollo comparte estructura de plantilla con el entrenamiento, lo que invalida cualquier conclusion de generalizacion.
- No se conoce ningun rendimiento del modelo: el split de test de 216 filas no se ha ejecutado.
- El test set no cubre contextos entre idiomas ni prompts de presion para adivinar.
- El rendimiento sobre documentos publicos reales, dialectos, contextos largos y terminologia especializada es desconocido.
- Riesgo de alucinacion: el modelo esta pensado para responder solo sobre el documento del prompt, pero no hay evaluacion que mida su tasa de alucinacion; no debe usarse como fuente autoritativa de normativa de servicios publicos.
- La longitud de contexto efectiva no esta documentada; el entrenamiento se limito a 512 tokens, lo que sugiere un rendimiento pobre en contextos largos.
- Sesgos conocidos: no disponibles; no se ha realizado revision humana del dataset ni evaluacion por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte de revisar los avisos del modelo base y de incluir los archivos de licencia requeridos antes de publicar.
- El autor recomienda sustituir el test set de desarrollo por ejemplos redactados de forma independiente y revisar todos los datos antes de una publicacion publica.
- Estado experimental: 48 descargas y 0 likes; es un prototipo de comportamiento sintetico, no un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ShreyaGupta12/civicguide-multi
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
