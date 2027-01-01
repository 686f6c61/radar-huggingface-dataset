# obuntu-os/obuntu-actor-pointer

## Resumen

OSMund Actor Pointer (identificador `obuntu-os/obuntu-actor-pointer`) es un modelo de red neuronal de pequeño tamaño entrenado desde cero por obuntu-os (ahora OSmund) para seleccionar objetivos sobre árboles de accesibilidad en escritorios que solo disponen de CPU. Su función es actuar como "puntero" de un agente de computer-use: dado un árbol de accesibilidad y una instrucción, devuelve el elemento objetivo para interactuar. Se distribuye como ONNX INT8 de 17,2 MB, con 35,1 ms de latencia p50 en CPU y 0 MB de VRAM, lo que lo hace apto para entornos sin GPU.

El modelo pertenece a la línea OSmund (antes Obuntu), un proyecto de agente de escritorio orientado a automatización de interfaces. Su relevancia radica en que resuelve la tarea de grounding de elementos de accesibilidad sin infraestructura de aceleración, manteniendo latencias por debajo de 100 ms en p95. Los nombres de archivo y del repositorio conservan el identificador antiguo `obuntu` por compatibilidad de descargas.

La información pública disponible es escasa: no se detallan arquitectura interna, número de parámetros ni composición del dataset de entrenamiento; únicamente se reporta un benchmark de 84 elementos con 100,0 % de precisión top-1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se reporta MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |
| Tamaño de artefacto | 17,2 MB |
| Librería | ONNX |
| Entrenamiento | desde cero (`from-scratch`) |
| Dominio declarado | computer-use (selección de elementos de árbol de accesibilidad) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (no se especifica si es un transformer, MLP, red de atención sobre árboles o un encoder de grafos), ni el número de parámetros, ni el volumen o composición del corpus de entrenamiento. El autor declara explícitamente que el entrenamiento es "100 % from scratch", pero no detalla el proceso (datos, objetivo de entrenamiento, si hubo fases de ajuste fino o preferencias).

El repositorio de código de entrenamiento está enlazado como `osmund-os/obuntu-ai` en GitHub, aunque los contenidos concretos del pipeline no aparecen descritos en la model card. Tampoco se documenta ninguna innovación técnica como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Selección de un elemento objetivo en un árbol de accesibilidad (grounding de la instrucción sobre nodos de accesibilidad).
- Ejecución en entornos CPU-only sin uso de VRAM (0 MB), pensada para escritorios sin GPU.
- Inferencia en formato ONNX INT8 con latencia reducida (35,1 ms p50, 98,3 ms p95 en CPU según el autor).
- Idioma declarado: inglés únicamente.
- No se documenta soporte de tool calling, function calling, capacidades de agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad de generación de texto abierta; el uso declarado es la selección de elementos.

## Casos de uso

- Automatización de escritorio con agentes de computer-use en equipos sin GPU: el modelo recibe el árbol de accesibilidad de una aplicación y devuelve el nodo a clicar, ejecutándose en CPU con 35,1 ms p50, lo que permite bucles de interacción rápidos en entornos de virtualización o thin clients.
- Ejecución de pruebas end-to-end sobre interfaces accesibles: un pipeline de CI puede invocar el puntero para localizar controles por descripción en lugar de selectores rígidos, reduciendo el mantenimiento de scripts de prueba en escritorios con aceleración limitada.
- Automatización de flujos internos de back-office (formularios, ERP legacy, aplicaciones de escritorio accesibles): integrado en un agente que interpreta instrucciones en inglés y delega el clic concreto en el puntero, sin requerir GPU en el puesto de trabajo.
- Asistentes de accesibilidad: la misma capacidad de grounding sobre árboles de accesibilidad puede usarse para sugerir o ejecutar la siguiente acción sobre un elemento identificado por descripción textual.
- Prototipado y evaluación de agentes de computer-use: el modelo permite medir la calidad de un pipeline de agentes sin costes de GPUs, con un benchmark reproducible sobre 84 elementos públicos de árbol de accesibilidad.
- Despliegue en entornos con restricciones de memoria: al ocupar 0 MB de VRAM y 17,2 MB en disco, encaja en contenedores pequeños, dispositivos embebidos con CPU x86 o ARM y sesiones de escritorio virtualizadas de recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| Elementos públicos de árbol de accesibilidad (n=84) | Top-1 accuracy | 100,0 % | Inferencia CPU, INT8 |
| Elementos públicos de árbol de accesibilidad (n=84) | Top-3 accuracy | 100,0 % | Inferencia CPU, INT8 |
| Latencia CPU | p50 | 35,1 ms | Inferencia CPU, INT8 |
| Latencia CPU | p95 | 98,3 ms | Inferencia CPU, INT8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (modelo CPU-only, formato ONNX INT8, 17,2 MB en disco).
- GPU recomendadas: no aplica; el autor declara explícitamente soporte CPU-only. Cualquier CPU moderna debería poder ejecutar un modelo ONNX de 17,2 MB, aunque no se especifican modelos de CPU concretos.
- Cabe en GPU consumer y en entornos sin GPU: sí, por diseño funciona sin GPU; no se han detallado pruebas con GPU.
- Opciones de despliegue: runtime de ONNX / ONNX Runtime en CPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el formato es ONNX, no GGUF ni safetensors de LLM).
- Latencia y throughput: 35,1 ms p50 y 98,3 ms p95 en CPU según el autor; no se publica throughput (peticiones por segundo) ni el hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| obuntu-os/obuntu-actor-pointer | no disponible | no disponible | ONNX INT8 | MIT | Puntero de elementos de accesibilidad en CPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican modelos comparables en la información proporcionada |

No se dispone de datos sobre modelos de la misma categoría (grounding de árboles de accesibilidad para computer-use) en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La única métrica publicada se basa en 84 elementos (n=84); el tamaño muestral es pequeño y no permite garantizar generalización a otros tipos de interfaz o árboles de accesibilidad.
- No se documenta la arquitectura ni el proceso de entrenamiento, lo que dificulta auditar sesgos, robustez o dependencias del dataset.
- Idioma declarado: únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación: no evaluado en la información disponible. Al devolver un nodo de un árbol de accesibilidad, un error se manifiesta como selección de un elemento incorrecto, no como texto inventado.
- Licencia MIT: permite uso comercial y modificación; no se reportan restricciones adicionales en la model card.
- El nombre del repositorio conserva el identificador antiguo `obuntu` por compatibilidad con descargas existentes; el proyecto actual se denomina OSmund.
- No se documenta ningún concierne de privacidad, aunque un modelo de computer-use procesa árboles de accesibilidad que pueden contener texto visible del usuario; conviene considerar este punto en producción.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado en el Hub (pipeline no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-pointer
- Proyecto OSmund: https://osmund.uk
- Código de entrenamiento: https://github.com/osmund-os/obuntu-ai
- Otros enlaces (papers, demos, blogs): no disponibles en la información proporcionada.
