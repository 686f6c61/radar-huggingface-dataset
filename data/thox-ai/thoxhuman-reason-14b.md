# Thox-ai/ThoxHuman-Reason-14B

## Resumen
ThoxHuman-Reason-14B es un empaquetado de THOX.ai sobre los pesos originales de Qwen3-14B de Alibaba Cloud. THOX no ha entrenado los pesos: la contribucion consiste en un perfil de sistema orientado a personas ("DigitalHuman"), un prompt pack de razonamiento empresarial y el THOX Knowledge Pack v0.1, junto con la configuracion de despliegue mediante Ollama, llama.cpp y GGUF. El objetivo es disponer de un asistente con disciplina de persona, razonamiento y llamadas a herramientas listo para ejecutarse en local o en servidor sin modificar los pesos base.

La relevancia es practica: permite obtener un modelo de 14 mil millones de parametros con cuantizacion Q4_K_M de 9,28 GB ejecutable en Ollama, con resultados medidos el 12 de diciembre de 2026 (GSM8K 90,0 %, MATH niveles 1-4 74,7 %, ARC-Challenge 94,0 %, y 100 % de invocaciones correctas de herramienta). Al ser los pesos identicos a Qwen3-14B bajo licencia Apache 2.0, el uso comercial queda cubierto por esa licencia.

Cabe señalar que el autor declara explicitamente que no es un modelo entrenado por THOX y que carece de persona fija propia: la calidad de la persona depende de la tarjeta de rol que aporte la aplicacion anfitriona en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3-14B) |
| Parametros totales | no disponible (nombre del modelo indica 14B; heredado de Qwen3-14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 9,28 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |
| Modelo base | Qwen/Qwen3-14B |
| Tipo de trabajo | empaquetado y configuracion, no entrenamiento |
| Tamano del repo | 0,0 GB (el archivo ejecutable se distribuye en Ollama) |

## Arquitectura y entrenamiento
No se aportan detalles de arquitectura propios: el modelo hereda la de Qwen3-14B de Alibaba Cloud, cuyos pesos son byte a byte identicos al release original. THOX no ha realizado entrenamiento ni fine-tuning; el trabajo se limita a un perfil de sistema orientado a personas, un paquete de prompts de razonamiento empresarial, el THOX Knowledge Pack v0.1 y el empaquetado (Modelfile, manifiesto, documentacion) para Ollama, llama.cpp y GGUF. La evaluacion de referencia se ejecuto con el modo de razonamiento activado (etiquetas think) y una semilla por elemento.

Las metricas reportadas el 12 de diciembre de 2026 corresponden a una sola ejecucion sobre el modelo publicado en Ollama: 150 elementos por conjunto, Ollama 0.40.20, prompt de sistema plano, sustituyendo el prompt de persona propio de la pagina para medir pesos, plantilla y ajustes. Los conjuntos son pequeños: el autor indica un margen de aproximadamente ±4 puntos con 150 elementos y ±7 con 50, medido en un unico PC, por lo que diferencias pequeñas deben tratarse como empates.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento activado (etiquetas think).
- Razonamiento matematico: GSM8K 90,0 % y MATH niveles 1-4 74,7 %.
- Razonamiento de sentido comun y cientifico: ARC-Challenge 94,0 %.
- Llamadas a funciones: 100 % de invocacion nativa en 146 prompts de function calling reservados; 61,0 % de coincidencia exacta con la llamada esperada; 100 % de abstenerse de llamar cuando ninguna herramienta aplica.
- Disciplina de persona: adopta el perfil DigitalHuman que la aplicacion anfitriona inyecta en ejecucion y declara ser sintetico si se le pregunta con sinceridad.
- Anclaje factual en el THOX Knowledge Pack v0.1 para respuestas sobre la plataforma THOX (8/8 en la prueba de grounding).
- Multilingue: solo ingles declarado en los metadatos de idioma.
- Pensado para ejecucion local (on-device) mediante Ollama y llama.cpp, aunque el archivo Q4_K_M de 9,28 GB supera la RAM de los dispositivos THOX (ThoxMini y ThoxClip tienen 12 GB), por lo que se recomienda ejecutarlo en PC o GPU.

## Casos de uso
- Asistentes con persona en aplicaciones de cara al usuario: la aplicacion inyecta una tarjeta de rol y el modelo mantiene esa voz durante la conversacion, con respuestas transparentes sobre su naturaleza sintetica; util en CRM, soporte y agentes de venta.
- Automatizacion de funciones y agentes: con 100 % de invocacion nativa, el modelo puede encadenar llamadas a herramientas aunque la coincidencia exacta de argumentos sea del 61,0 %, por lo que con validacion previa o esquemas estrictos resulta apto para orquestaciones multi-paso.
- Resolucion de problemas matematicos y financieros: con 90 % en GSM8K y 74,7 % en MATH, es valido para ejercicios escolares, estimaciones de costes y calculos paso a paso en un asistente interno.
- Atencion al cliente con tutores estrictos: el 100 % de no invocar herramientas cuando ninguna aplica reduce los falsos positivos en sistemas donde una llamada no autorizada tiene coste o consecuencias.
- Respuestas sobre documentacion interna de la plataforma THOX: el Knowledge Pack v0.1 cubre contenidos de la plataforma, util para portales de ayuda y asistentes de soporte interno.
- Ejecucion en local en estaciones de trabajo: al distribuir un GGUF Q4_K_M de 9,28 GB compatible con Ollama, puede desplegarse en PCs con GPU de consumo sin depender de la nube, lo que encaja con escenarios de privacidad de datos.
- Evaluacion y prototipado de personas sinteticas: su perfil de sistema permite probar rapidamente distintas tarjetas de rol en un asistente sin reentrenar.

## Benchmarks y rendimiento

Evaluacion THOX estandar del 12 de diciembre de 2026 (Ollama 0.40.20, thinking on, semilla por elemento, 150 elementos por conjunto, prompt de sistema plano). El modelo base no fue evaluado, por lo que no hay columna de comparacion.

| Prueba | Base Qwen3-14B | ThoxHuman-Reason-14B |
|---|---|---|
| GSM8K (precision) | no medido | 90,0 % |
| MATH niveles 1-4 (precision) | no medido | 74,7 % |
| ARC-Challenge (precision) | no medido | 94,0 % |
| Llamadas a herramientas: llamada nativa realizada | no medido | 100,0 % |
| Llamadas a herramientas: coincidencia exacta | no medido | 61,0 % |
| No invocar herramienta cuando ninguna aplica | no medido | 100,0 % |
| Mediana de tokens de respuesta en GSM8K | no medido | 1.076 |
| Mediana de tokens de respuesta en MATH | no medido | 2.010 |
| Mediana de tokens de respuesta en ARC | no medido | 402 |

Dato adicional de la tarjeta anterior (medido el 1 de noviembre de 2026): 27,67 tokens por segundo en generacion de texto largo, huella de 10,49 GB y 8/8 en el anclaje del Knowledge Pack.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo Q4_K_M ocupa 9,28 GB; la huella declarada en la tarjeta anterior es de 10,49 GB, por lo que se recomienda al menos 12 GB de memoria libre de GPU o de sistema.
- Dispositivos THOX: no apto; ThoxMini y ThoxClip tienen 12 GB y el propio autor indica que no esta dimensionado para ellos.
- GPU recomendadas: no disponibles; el autor indica que funciona en PC o GPU a traves de Ollama.
- GPU de consumo: no se confirma ningun modelo concreto compatible; con 12 GB o mas de VRAM (por ejemplo, tarjetas de gama media-alta) encaja por tamano, pero no hay prueba publicada por modelo.
- Despliegue: Ollama (`ollama run Thox-ai/thoxhuman-reason-14b`) y llama.cpp mediante el GGUF; no hay informacion sobre vLLM, TGI, SGLang u otros motores con soporte de este empaquetado.
- Rendimiento: 27,67 tokens por segundo en texto largo (1 de noviembre de 2026) y 10,49 GB de huella; el hardware empleado en esa medicion no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pruebas relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHuman-Reason-14B | 14B (según nombre) | no disponible | GSM8K 90,0 %, MATH L1-4 74,7 %, ARC-C 94,0 %, tool exact 61,0 % | apache-2.0 | Ollama y GGUF; repo de HF de 0,0 GB con empaquetado |
| Qwen/Qwen3-14B (base) | 14B | no disponible | no medido en esta ficha | apache-2.0 | pesos originales en HF |
| Otros empaquetados GGUF de Qwen3-14B | 14B | no disponible | no disponible | apache-2.0 (segun el base) | multiples en HF/Ollama |

La comparativa se limita al propio Qwen3-14B y a empaquetados similares: como los pesos de ThoxHuman-Reason-14B son identicos al base, cualquier diferencia de rendimiento deberia provenir de la configuracion, la plantilla y los prompts, y no del entrenamiento.

## Limitaciones y advertencias
- No es un modelo entrenado por THOX: todas las mejoras pretenden venir de configuracion y del prompt pack; los pesos base pueden perfectamente producir resultados equivalentes o superiores con un prompt bien elaborado.
- No tiene persona fija propia: la calidad de la persona depende de la tarjeta de rol que aporte la aplicacion anfitriona; las pruebas publicadas se ejecutaron sin tarjeta de rol.
- Resultados con tamanos de muestra reducidos (150 elementos) y sobre un unico PC: el autor reconoce ±4 puntos y ±7 puntos de margen; diferencias pequeñas no son concluyentes.
- El modelo base no fue evaluado, por lo que no existe comparacion directa que demuestre una mejora atribuible a THOX.
- Idiomas: solo ingles declarado; no hay soporte acreditado para castellano u otras lenguas.
- Alucinacion y sesgos: no se documentan sesgos conocidos ni estrategias de mitigacion; el anclaje del Knowledge Pack solo cubre contenidos de la plataforma THOX y se midio con 8 elementos.
- Tool calling: aunque el 61,0 % de coincidencia exacta es bajo para argumentos estrictos, puede provocar errores en integraciones sin validacion de esquema.
- Longitud de contexto no documentada en la tarjeta, por lo que el diseno de aplicaciones debe fijar el limite en tiempo de ejecucion.
- La licencia Apache 2.0 del base permite uso comercial, pero no se especifica la de los artefactos adicionales (perfil de persona, prompt pack y Knowledge Pack v0.1).
- El autor indica que la tarjeta previa contenia afirmaciones (27,67 tok/s, 10,49 GB, 8/8) no re-medidas para la version actual.
- Almacenamiento: el repo de Hugging Face ocupa 0,0 GB y solo contiene empaquetado; el archivo ejecutable esta en Ollama, con hash SHA256 publicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxhuman-reason-14b`
- Recursos de la tarjeta:
  - https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B/resolve/main/assets/thoxhuman-reason-14b-badges.png
  - https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B/resolve/main/assets/thoxhuman-reason-14b-stack.png
  - https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B/resolve/main/assets/thoxhuman-reason-14b-accuracy.png
  - https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B/resolve/main/assets/thoxhuman-reason-14b-tools.png
  - https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B/resolve/main/assets/thoxhuman-reason-14b-tokens.png
