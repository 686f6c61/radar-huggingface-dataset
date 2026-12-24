# Thox-ai/ThoxWork-Analyst-8B

## Resumen
ThoxWork-Analyst-8B es un modelo de generación de texto publicado por Thox-ai que no entrena pesos propios: empaqueta el modelo base Qwen/Qwen3-8B con una configuración, un perfil de sistema y un "Knowledge Pack" propios de la plataforma THOX Work para sitios MeshGroup. El autor declara explícitamente que se trata de un empaquetado ("configuration-derived"), no de un ajuste fino: los pesos son los de Qwen3-8B y la distribución se hace vía Ollama, con cuantización Q4_K_M de 5,23 GB.

El modelo está orientado a despliegue local-first y on-device sobre los dispositivos de THOX (ThoxMini y ThoxClip, ambos con SoC Allwinner A733 y 12 GB de RAM), con una ventana configurada de 32.768 tokens y un pico de consumo medido en la placa de 10.028 MB. La licencia es Apache-2.0, heredada del base, con la obligación de conservar el aviso de Apache para el material de Qwen; los elementos propiedad de THOX son el perfil de sistema, el knowledge pack y el empaquetado.

Su relevancia es limitada y de nicho: no es un modelo nuevo sino una capa de configuración sobre Qwen3-8B, publicada con su propia ficha, prompt de sistema y ajustes. Los resultados publicados (GSM8K 89,3 %, MATH niveles 1–4 73,3 %, ARC-Challenge 92,7 %) corresponden a los pesos compartidos, medidos una sola vez el 3 de diciembre de 2026 con 150 ítems por conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, base Qwen/Qwen3-8B (detalles internos del base no disponibles en la informacion proporcionada) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion THOX en Q4_K_M) |
| Tipos de cuantizacion | Q4_K_M (unico publicado, 5,23 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache) |
| Formato de pesos | GGUF via Ollama (Modelfile, manifest y Knowledge Pack en el repositorio) |

## Arquitectura y entrenamiento
El modelo no introduce arquitectura nueva: reutiliza los pesos de Qwen3-8B, un transformer de 8.000 millones de parámetros del que la ficha no detalla capas, número de cabezas ni composición del dataset de entrenamiento. THOX declara de forma explícita que no ha entrenado estos pesos y que su aportación es la configuración: prompt de sistema del THOX Work MeshGroup Model Kit, ajustes de ejecución y un Knowledge Pack versionado. Esto implica que no hubo RLHF ni DPO por parte del autor de esta ficha, y que el comportamiento observado depende del prompt de sistema y de la plantilla del modelo base.

Un detalle relevante es que este listado comparte fichero de pesos con Thox-ai/thoxmeshgroup-federated-8b: ambas páginas sirven el mismo archivo (SHA256 `a3de86cd1c132c82…`) y solo difieren en nombre, prompt de sistema y parámetros de ejecución. Los benchmarks publicados se realizaron con un prompt de sistema plano (sustituyendo la persona de la ficha), de modo que miden pesos, plantilla y ajustes, no la configuración de marca. El único resultado publicado en la ficha es de 2026-12-03 (150 ítems por set, pensamiento activado, semilla por ítem), con un margen de ±4 puntos a 150 ítems y ±7 a 50, y sin columna del modelo base porque no se evaluó.

## Capacidades
- Generación de texto en inglés con razonamiento paso a paso (modo de pensamiento activado en la evaluación publicada).
- Aritmética y razonamiento matemático: 89,3 % en GSM8K y 73,3 % en MATH niveles 1–4.
- Razonamiento de sentido común y conocimientos: 92,7 % en ARC-Challenge.
- Llamada a funciones (tool calling) nativa: 100 % de las 146 peticiones retenidas generan una llamada nativa; 52,7 % de coincidencia exacta con la llamada esperada.
- Abstención selectiva: 100 % de no invocar herramienta cuando ninguna ofrecida aplica (100 preguntas de control).
- Capacidades heredadas de Qwen3-8B no verificadas en esta ficha (multilingüismo, código, agentes multi-paso): no disponibles.
- Orientado a despliegue en local sobre dispositivos THOX y a integración en flujos empresariales MeshGroup con aislamiento por sitio.

## Casos de uso
- Atención y consulta documental en sedes empresariales MeshGroup: el Knowledge Pack y el prompt de sistema permiten responder con "grounding" sobre la base de conocimiento local (8/8 en la prueba de grounding del autor) dentro de un dominio de seguridad aislado.
- Asistente de cálculo financiero o presupuestario: el 89,3 % en GSM8K y el 73,3 % en MATH niveles 1–4 lo hacen apto para cálculos encadenados en consultas internas, con 1.032 y 1.826 tokens medianos de respuesta respectivamente (respuestas largas, a tener en cuenta en el presupuesto de contexto).
- Automatización de flujos con herramientas internas: con 100 % de llamadas nativas y 52,7 % de coincidencia exacta, encaja en orquestadores que validan esquemas y reintentan, no en ejecución directa sin supervisión.
- Despliegue en borde (edge) con RAM limitada: cabe en ThoxMini y ThoxClip con 10.028 MB de pico y 32.768 tokens de contexto, sin necesidad de GPU dedicada.
- Clasificación y enrutado de peticiones: la tasa del 100 % de abstención cuando ninguna herramienta aplica lo hace útil como primera etapa de un router que decide entre responder, derivar o invocar herramienta.
- Entornos con requisitos de privacidad: al ejecutarse en local vía Ollama sobre el dispositivo, los datos no salen del sitio, lo que facilita el cumplimiento en entornos corporativos.
- Punto de partida para equipos que ya usan Qwen3-8B: sirve como plantilla de Modelfile y de knowledge pack versionado para replicar la configuración en otros dominios.

## Benchmarks y rendimiento
Evaluación estándar THOX realizada el 2026-12-03 sobre el modelo Ollama publicado (ollama 0.40.17, pensamiento activado, semilla por ítem, prompt de sistema plano, 150 ítems por conjunto):

| Test | Base Qwen3-8B | ThoxWork-Analyst-8B |
|---|---|---|
| GSM8K accuracy | no medido | 89,3 % |
| MATH L1–4 accuracy | no medido | 73,3 % |
| ARC-Challenge accuracy | no medido | 92,7 % |
| Tool calls: llamada nativa realizada | no medido | 100,0 % |
| Tool calls: coincidencia exacta | no medido | 52,7 % |
| No invocar cuando ninguna herramienta aplica | no medido | 100,0 % |
| Tokens medianos de respuesta en GSM8K | no medido | 1.032 |
| Tokens medianos de respuesta en MATH | no medido | 1.826 |
| Tokens medianos de respuesta en ARC | no medido | 525 |

Medición adicional del autor (2026-11-01, CPU): 8,73 tok/s en generación de texto largo, huella de 6,68 GB y grounding 8/8 en el Knowledge Pack. No hay columna del modelo base ni resultados de MMLU, HumanEval u otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware
- VRAM/RAM: la distribución Q4_K_M ocupa 5,23 GB de fichero (5.225.374.496 bytes) y consume un pico medido de 10.028 MB de RAM en placa con contexto de 32.768 tokens.
- GPU recomendadas: no se especifican GPU en la información; el despliegue publicado se ha medido en CPU.
- Consumer GPU: el peso Q4_K_M de 5,23 GB requiere al menos ~6 GB de VRAM solo para pesos; con 32.768 tokens de contexto el consumo real será mayor. No se publica una cifra de VRAM para GPU.
- Dispositivos de referencia: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB).
- Despliegue: Ollama (`ollama run Thox-ai/thoxwork-analyst-8b`), con etiqueta `Thox-ai/thoxwork-analyst-8b:latest`. Compatible con llama.cpp por ser GGUF. vLLM, TGI y otros backends no se mencionan.
- Throughput: 8,73 tok/s en texto largo medido en CPU (2026-11-01). No hay datos de latencia p95 ni de throughput en GPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWork-Analyst-8B | 8B | 32.768 | GSM8K 89,3 %; ARC 92,7 %; MATH L1–4 73,3 %; tool calls exactas 52,7 % | Apache-2.0 | Ollama y Hugging Face (empaquetado) |
| Thox-ai/thoxmeshgroup-federated-8b | 8B (mismo fichero SHA256) | no disponible | los mismos resultados (pesos compartidos) | Apache-2.0 | Ollama y Hugging Face |
| Qwen/Qwen3-8B (modelo base) | 8B | no disponible en esta ficha | no evaluado por THOX | Apache-2.0 | Hugging Face |

La única comparativa verificable es con su base y con la ficha hermana que comparte pesos; resultados de otros modelos 8B no se han publicado en la información disponible.

## Limitaciones y advertencias
- No es un modelo ajustado: THOX no ha entrenado los pesos. El comportamiento diferenciado depende del prompt de sistema y del knowledge pack, no de un cambio en los parámetros.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Resultados no concluyentes: 150 ítems por conjunto implican ±4 puntos de margen (±7 a 50 ítems), medidos en un solo PC; el autor recomienda tratar cifras próximas como empate.
- No hay columna del modelo base: la ganancia frente a Qwen3-8B no está demostrada.
- La coincidencia exacta en tool calling (52,7 %) es baja para ejecución autónoma; requiere validación de esquema y lógica de reintento.
- Las respuestas matemáticas son muy largas (1.826 tokens medianos en MATH y 1.032 en GSM8K), lo que reduce el contexto efectivo disponible en una ventana de 32.768 y aumenta el coste en local.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al heredarse los pesos de Qwen3-8B, los riesgos son los del base.
- Uso comercial: permitido por Apache-2.0, pero hay que conservar el aviso de copyright/licencia de Apache-2.0 del material original; los elementos de THOX (perfil de sistema, knowledge pack, empaquetado) tienen su propia consideración.
- Casi nula adopción pública: 0 descargas y 0 "likes" en el momento de la consulta; el soporte y la continuidad del proyecto no están garantizados.
- El repositorio es de empaquetado: los pesos se sirven desde Ollama y proceden del modelo base fijado.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Analyst-8B
- Ficha hermana en Ollama con los mismos pesos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Fichero de pesos (Q4_K_M, 5,23 GB): https://huggingface.co/Thox-ai/ThoxWork-Analyst-8B/resolve/main/ (etiqueta `Thox-ai/thoxwork-analyst-8b:latest`)
- Recursos de la ficha: `assets/thoxwork-analyst-8b-badges.png`, `assets/thoxwork-analyst-8b-stack.png`, `assets/devices.png`, `assets/thoxwork-analyst-8b-accuracy.png`, `assets/thoxwork-analyst-8b-tools.png`, `assets/thoxwork-analyst-8b-tokens.png` (en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
