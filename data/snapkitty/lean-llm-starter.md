# Snapkitty/lean-llm-starter

## Resumen

Lean LLM Starter es un repositorio publicado en Hugging Face por el usuario Snapkitty que no contiene pesos de un modelo de lenguaje, sino un arnés de verificación determinista para demostraciones matemáticas generadas por LLM. El sistema trata al modelo como un motor de propuestas no fiable y a Lean 4 como núcleo de verificación fiable: el LLM sugiere artefactos de demostración, una capa Prolog aplica reglas de autorización y política de ejecución, y el kernel de Lean 4 parsea y type-checkea la demostración. Solo se acepta una demostración cuando Lean la valida, nunca porque el modelo afirme que es correcta.

El paquete incluye el kernel de verificación en Lean 4, un esquema JSON de demostraciones al estilo Granite, guardas contra sintaxis de Lean 3 y contra el uso de `sorry`, una capa de autorización y reintentos en Prolog, un servidor de inferencia dockerizado, un arnés de evaluación tipo MiniF2F y un diseño de salida de verificación preparada para registros WORM. La inferencia es intencionadamente no fiable y puede usar Granite, Llemma, servidores compatibles con llama.cpp o backends compatibles con vLLM.

Es relevante ahora porque aborda uno de los puntos débiles de los LLM en matemáticas: la imposibilidad de confiar en su salida. En lugar de mejorar la generación, el proyecto impone una frontera de confianza estricta y auditable, lo que lo hace adecuado para pipelines donde la corrección formal es un requisito y no una aspiración. No se publican parámetros, contexto ni benchmarks del modelo de inferencia, porque el artefacto distribuido es el arnés, no un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al artefacto: arnés de verificación (Lean 4 + Prolog + servidor de inferencia); el LLM subyacente es intercambiable (Granite, Llemma, llama.cpp, vLLM) |
| Parametros totales | No disponible (el repositorio no distribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del backend de inferencia elegido) |
| Tipos de cuantizacion | No disponible (depende del backend; se menciona compatibilidad con llama.cpp) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MPL-2.0 |
| Formato de pesos | No disponible; el repositorio contiene código Lean 4, Prolog, Python, Dockerfiles y fixtures JSONL |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo. Define una arquitectura de sistema en tres capas con separación explícita de responsabilidades. La capa Lean 4 actúa como kernel matemático fiable: parsea los artefactos de demostración generados, valida la estructura del teorema, rechaza sintaxis no soportada, bloquea `sorry`, rechaza sintaxis malformada de Lean 3, type-checkea las demostraciones enviadas y produce resultados de verificación deterministas. La capa Prolog es la superficie de gobernanza: comprueba autorizaciones, valida esquemas, controla reintentos, enruta la verificación, aplica políticas de ejecución y rechaza ejecuciones no autorizadas. La capa de inferencia es no fiable por diseño y solo propone pasos de demostración en el esquema esperado.

El flujo es: intención del operador, puerta de autorización en Prolog, propuesta de demostración del LLM, validación de esquema, parseo y verificación en Lean 4, y salida de artefacto verificado o rechazo determinista. El esquema JSON de artefactos incluye campos como `id`, `statement`, `context`, `tacticHint` y `meta`, con firma de operador Ed25519, límite de pasos (`maxSteps`) y una lista blanca de tácticas permitidas (`rw`, `simp_all`, `norm_num`, `linarith`, `nlinarith`, `aesop`, `apply`, `exact`, `intro`, `cases`, `induction`, `constructor`, `field_simp`, `ring_nf`, `omega`). No se documentan datos de entrenamiento, número de tokens, RLHF ni DPO porque no hay modelo entrenado en el paquete.

## Capacidades

- Verificación formal determinista de demostraciones generadas por LLM mediante type-checking en Lean 4.
- Rechazo explícito de `sorry` y de sintaxis de Lean 3, lo que evita aceptar demostraciones incompletas o incompatibles.
- Validación de esquema JSON antes de invocar el kernel, con campos obligatorios y lista blanca de tácticas.
- Autorización y control de ejecución mediante Prolog, con firma de operador Ed25519 en los metadatos.
- Bucle de reintentos configurable (por ejemplo, tres intentos) para propuestas fallidas.
- Arnés de evaluación tipo MiniF2F con fixture JSONL de teoremas de muestra.
- Servidor de inferencia dockerizado y compatible con backends locales (Granite, Llemma, llama.cpp, vLLM).
- Generación de resultados de verificación exportables a registros de auditoría WORM.
- No incluye capacidades multimodales, de audio ni de tool calling genérico; su interfaz es el esquema de demostración y el kernel Lean.

## Casos de uso

- Verificación de demostraciones matemáticas generadas por LLM: el modelo propone un artefacto JSON con teorema y táctica, y Lean 4 decide si es válido; adecuado para investigación en razonamiento formal donde no se puede confiar en la salida del modelo.
- Evaluación reproducible de modelos en MiniF2F: el arnés `run_minif2f.py` ejecuta teoremas de referencia y registra aprobados y fallidos, lo que permite comparar backends de inferencia con un criterio determinista.
- Pipeline de CI para matemáticas formales: integrar `lake build` y `lake exe verify` en un flujo de integración continua que rechace cualquier propuesta con `sorry` o sintaxis inválida antes de fusionar.
- Auditoría con evidencia permanente: exportar los resultados de verificación a registros WORM para conservar la traza de qué demostraciones se aceptaron, con qué firma de operador y bajo qué política Prolog.
- Orquestación con políticas de autorización: usar la capa Prolog para limitar qué tácticas, cuántos pasos y qué operadores pueden ejecutar verificaciones, útil en entornos multiusuario o regulados.
- Sustitución de backends de inferencia: desplegar el servidor dockerizado con Granite, Llemma o un servidor compatible con llama.cpp y comparar tasas de verificación sin cambiar el kernel ni el esquema.
- Prototipado de asistentes de demostración: conectar un LLM local al bucle de reintentos para generar candidatos y dejar que Lean filtre, reduciendo el coste de revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un arnés de evaluación tipo MiniF2F y un fixture de teoremas de muestra, pero no incluye cifras de tasa de verificación, latencia ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del backend y del modelo elegido (Granite, Llemma u otro), no del arnés.
- GPU recomendadas: no disponible; el repositorio no fija requisitos de GPU. La inferencia puede ejecutarse en local con backends compatibles con llama.cpp o vLLM.
- Cabe en GPU de consumo: no disponible como dato del proyecto; dependerá del modelo de inferencia conectado. El servidor de inferencia se distribuye como contenedor Docker.
- Opciones de despliegue: Docker (`inference/Dockerfile`), Docker Compose (`docker-compose.yml` e `infra/verification-loop/docker-compose.yml`), servidores compatibles con llama.cpp y vLLM, y ejecución local de Lean 4 con `lake` y de Prolog con `swipl`.
- Latencia y throughput: no disponibles. La verificación en Lean 4 es determinista, pero no se publican tiempos por teorema.

## Comparativa con modelos similares

| Proyecto | Enfoque | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lean LLM Starter (Snapkitty) | Arnés LLM + Prolog + Lean 4 | Sí, kernel Lean 4 con rechazo de `sorry` | MPL-2.0 | Hugging Face y GitHub |
| LeanDojo | Entorno de interacción con Lean para entrenamiento y evaluación | Sí, basado en Lean | No disponible en la información | Repositorio público |
| MiniF2F | Benchmark de teoremas formales | Depende del verificador usado | No disponible en la información | Benchmark público |

No se dispone de datos comparativos de rendimiento entre estos proyectos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no debe evaluarse como un LLM con parámetros, contexto o benchmarks propios.
- La calidad de las propuestas depende enteramente del backend de inferencia conectado; el arnés solo filtra, no mejora la generación.
- El soporte de idiomas declarado es únicamente inglés, lo que limita enunciados y documentación en otros idiomas.
- La lista blanca de tácticas es cerrada; demostraciones válidas que requieran tácticas no incluidas serán rechazadas.
- El rechazo de sintaxis de Lean 3 y de `sorry` es deliberado, pero puede producir falsos negativos en artefactos legítimos mal formateados.
- No se publican métricas de tasa de verificación, latencia ni cobertura del fixture MiniF2F, por lo que no es posible estimar su rendimiento en producción.
- La licencia MPL-2.0 permite uso comercial con obligaciones de compartir modificaciones de los archivos cubiertos; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- El uso de firmas Ed25519 con marcadores de posición (`ED25519_SIG_PLACEHOLDER`) exige sustituirlas por claves reales antes de cualquier despliegue.
- Riesgo de alucinación del LLM subyacente: mitigado por el kernel, pero no eliminado en la fase de propuesta; el sistema puede consumir reintentos sin éxito.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/lean-llm-starter
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/lean-llm-starter
- Lean 4: https://lean-lang.org/
- Mathlib: https://leanprover-community.github.io/mathlib4_docs/
- MiniF2F: https://github.com/openai/miniF2F
- SWI-Prolog: https://www.swi-prolog.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
