# ParshvPatel10/gpt2-surprise-web

## Resumen

GPT-2 Surprise Web es una redistribucion especializada de GPT-2 small de OpenAI, publicada por el usuario ParshvPatel10, disenada para medir la "sorpresa" (perplejidad por token) que GPT-2 experimenta ante un texto dado. En lugar de devolver texto generado, el modelo recibe una secuencia de token ids y retorna, para cada token siguiente, un valor numerico de sorpresa. Esta pensado para ejecutarse en el navegador del usuario dentro de una entrada de blog que discutre detectores de escritura con IA.

El artefacto no sigue el formato habitual de pesos de Hugging Face: es un contenedor propio de aproximadamente 130 MB que empaqueta un grafo ONNX, los pesos de GPT-2 small en 8 bits (con una escala por columna) y la lista de merges del tokenizador BPE. Su relevancia es practica: permite reproducir en dispositivo una senal de perplejidad ligera y aislada, sin depender de APIs externas, y con una precisión verificada contra el detector original (variacion maxima de 0.0048 en 53 textos en ingles).

El modelo base es GPT-2 small con contexto de 1024 tokens y licencia MIT. No obstante, conviene subrayar la advertencia explícita del autor: la perplejidad no es prueba de que un texto haya sido escrito por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | aproximadamente 124 millones (GPT-2 small de OpenAI) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (GPT-2 small estandar) |
| Tipos de cuantizacion | pesos int8 con una escala por columna, empaquetados en contenedor propietario |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | contenedor propio (grafo ONNX + pesos int8 + merges del tokenizer); no es un ONNX estandar |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de GPT-2 small de OpenAI: transformer decoder-only con 12 capas, dimension de embedding de 768 y mecanismo de atencion causal estandar. El redistribuidor no ha reentrenado el modelo; ha exportado el peso de GPT-2 small a un contenedor especifico con el grafo ONNX serializado, cuantizacion por columna en 8 bits para los pesos y la lista de merges del tokenizador BPE para poder tokenizar en cliente.

La innovacion tecnica relevante no esta en la arquitectura, sino en el empaquetado y el proposito: el contenedor permite cargar el modelo en el navegador y calcular la sorpresa por token (log-probabilidad negativa del token observado bajo el modelo) como senal auxiliar para un detector de texto generado por IA. El script export_gpt2.py del repositorio Proveance describe el formato y permite recrear el archivo. Segun el autor, el detector original experimenta una variacion maxima de 0.0048 en sus puntuaciones finales al usar esta version cuantizada, sin cambios de etiqueta en una muestra de 53 textos en ingles. No se documentan detalles sobre el proceso de cuantizacion calibrada ni sobre damage de precision por capas.

## Capacidades

- Calculo de sorpresa por token para medir perplejidad en textos en ingles.
- Inferencia en dispositivo de cliente en el navegador (gracias al contenedor ONNX y pesos de 8 bits).
- Integracion como senal auxiliar en pipelines de deteccion de texto generado por IA (Provenance).
- Tokenizacion BPE integrada (requiere los merges incluidos en el contenedor).
- No esta disenado para generacion de texto libre ni para tareas de chat: la salida principal son los valores de log-probabilidad.
- Soporte multilingue limitado al ingles (idioma unico declarado).
- No se reportan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Deteccion de texto generado por IA en el navegador: el modelo calcula la perplejidad del texto introducido por el usuario; dada su baja huella de memoria (alrededor de 130 MB con pesos int8) y la ejecucion local, es adecuado para una demo interactiva en una pagina web donde el lector vea el analisis sin enviar su texto a un servidor.
- Senal complementaria en clasificadores de autoridad: en lugar de usar la perplejidad como veredicto unico, se integra como caracteristica adicional (junto a clasificadores entrenados y heurrestitica de estilo) en un detector de procedencia, tal y como hace el proyecto Proveance.
- Investigacion sobre calibracion de modelos de lenguaje: el modelo permite estudiar la relacion entre perplejidad y generacion automatica sobre textos en ingles sin infraestructura de servidor.
- Ensayo de metodos de artefacto DEBUG/DNS: extracciones controladas de la distribucion predictiva en entorno aislado (por ejemplo, para evaluar métodos de comparacion de modelos) sin acceso a ventilation de red.
- Evaluacion de riesgo de falsos positivos: al permitir calcular la sorpresa en cliente, facilita construir analisis de casos donde texto humano cuidadosamente escrito obtiene perplejidades bajas (el propio autor menciona este fenomeno).
- Fines docentes: ejemplos didacticos sobre como funciona un transformer (log-probabilidades y next-token prediction) con un modelo que cabe en un contenedor pequeno y ejecutable en Node o navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de precision reportado por el autor es la desviacion maxima de 0.0048 en las puntuaciones finales del detector Proveance sobre 53 textos en ingles, sin cambios de etiqueta. No se aportan MMLU, HumanEval, GSM8K ni valores de perplejidad de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con alrededor de 130 MB en disco (pesos int8 mas grafo ONNX y tokenizer), la huella de memoria en ejecucion se mantiene en el orden de cientos de MB.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecutarse en CPU, incluido el navegador del cliente.
- GPU de consumo: no requiere GPU dedicada; funciona en cualquier CPU moderna con soporte WebAssembly/ONNX Runtime Web.
- Opciones de despliegue: inferencia via ONNX Runtime (Web o en servidor), Node, o escritorio. No esta preparado para vLLM, TGI, llama.cpp ni Ollama, dado el formato de contenedor propietario y su objetivo de solo calcular sorpresa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 Surprise Web | aprox. 124 M | 1024 | Sorpresa por token | MIT | Hugging Face (contenedor custom) |
| GPT-2 small (OpenAI) | aprox. 124 M | 1024 | Logits / texto generado | MIT | Hugging Face |
| distilgpt2 | aprox. 82 M | 1024 | Logits / texto generado | Apache 2.0 | Hugging Face |
| GPT-2 medium | aprox. 355 M | 1024 | Logits / texto generado | MIT | Hugging Face |

No hay resultados comparativos de rendimiento disponibles; la distincion de GPT-2 Surprise Web frente a las alternativas es su empaquetado cuantizado en 8 bits, su formato de salida de perplejidad y su integracion con un detector en navegador.

## Limitaciones y advertencias

- La perplejidad es una senal debil: el propio autor advierte de que un texto humano cuidado puede ser igual de predecible que uno generado por IA, por lo que no debe usarse como prueba concluyente de autoria.
- Solo soporta ingles; el rendimiento en castellano y en otros idiomas no esta evaluado y la tokenizacion BPE de GPT-2 esta optimizada para ingles.
- Contexto limitado a 1024 tokens, lo que restringe el analisis a textos o fragmentos cortos.
- La muestra de validacion se reduce a 53 textos en ingles, sin evaluacion de sesgos por genero, dominio o registro linguistico.
- El contenedor es un formato propio no estandar: no se puede cargar directamente con scripts estandar de Hugging Face sin usar el exportador incluido en el repositorio Proveance; conviene verificar el SHA-256 publicado antes de usarlo.
- La cuantizacion a 8 bits con una escala por columna puede introducir errores numericos en la log-probabilidad (no medidos por token, solo agregados por el detector).
- La licencia MIT permite uso comercial, pero el usuario debe cumplir tambien con las condiciones del proyecto base de OpenAI y con las recomendaciones de uso responsable del autor.
- Riesgo de interpretacion erronea por parte del usuario final: es facil malinterpretar una puntuacion de sorpresa baja como prueba de generacion automatica y producir falsas acusaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParshvPatel10/gpt2-surprise-web
- Modelo base: https://huggingface.co/openai-community/gpt2
- Repositorio Proveance: https://github.com/ParshvCrafts/Provenance
- Exportador del contenedor: https://github.com/ParshvCrafts/Provenance/blob/main/browser/export_gpt2.py
- Entrada de blog con la demo: https://parshvpatel.com/writing/ai-writing-detector-false-accusations
