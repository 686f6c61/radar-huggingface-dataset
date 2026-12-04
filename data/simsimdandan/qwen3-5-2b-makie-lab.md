# SimSimDanDan/qwen3.5-2b-makie-lab

## Resumen

Qwen3.5-2B for Makie Lab es una exportación del modelo Qwen3.5-2B de Alibaba Qwen, empaquetada por el usuario SimSimDanDan para su uso en MantleToolbox, un entorno de inferencia WebGPU orientado a navegador. El modelo conserva los pesos base de Qwen3.5-2B cuantizados a Q4_K e incorpora una caché KV en FP16 precalculada con 154.434 tokens procedentes de la documentación del ecosistema Makie.jl, la biblioteca de visualización científica del lenguaje Julia. El objetivo es ofrecer asistencia contextual sobre la API de Makie directamente en el navegador, sin depender de servidores externos.

Se trata de un artefacto de despliegue más que de un modelo nuevo: no hay evidencia de un ajuste fino adicional sobre los pesos de Qwen3.5-2B, sino de una preparación específica para WebGPU con verificación de integridad por SHA-256 de cada fragmento de pesos. El repositorio ocupa 3,1 GB y se distribuye en dos ficheros de pesos empaquetados por rangos de bytes, junto con un `browser-assets.tar.gz` que contiene el manifiesto del grafo, WGSL precompilado, tokenizer y constantes.

La relevancia actual radica en el interés por ejecutar modelos de lenguaje pequeños directamente en el cliente, con privacidad de datos y latencia baja, aplicados a dominios técnicos concretos como la visualización científica en Julia. La licencia Apache-2.0 del modelo base facilita su reutilización comercial, aunque la documentación de Makie incorporada está bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B) |
| Parámetros totales | 2 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 154.434 tokens de caché KV precalculada; ventana nativa del modelo base no disponible |
| Tipos de cuantización | Q4_K para pesos; caché KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo); MIT (documentación Makie incluida) |
| Formato de pesos | Paquetes de pesos por rangos de bytes (byte-range packs); assets en `browser-assets.tar.gz` con manifiesto de grafo y WGSL precompilado |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer decoder-only de 2 mil millones de parámetros desarrollado por Alibaba Qwen. La exportación de SimSimDanDan no modifica la arquitectura: mantiene la pila de atención estándar del modelo base y aplica cuantización Q4_K a los pesos para reducir el tamaño a 3,1 GB, lo que permite su descarga y ejecución en un navegador con WebGPU. La caché KV se almacena en FP16 y está precalculada sobre 154.434 tokens de la documentación de Makie.jl correspondiente al commit `3f107ca315939b259b876db20dc494688d591900`.

El proceso de preparación incluye la compilación del grafo de cómputo a WGSL (WebGPU Shading Language), el empaquetado de pesos en dos ficheros de rangos de bytes y la inclusión de un manifiesto de grafo, tokenizer y constantes en `browser-assets.tar.gz`. El navegador verifica el SHA-256 de cada fragmento de pesos solicitado, lo que garantiza la integridad de la descarga. No se documenta en la información disponible si hubo entrenamiento adicional, RLHF, DPO ni ajuste fino sobre el modelo base; la model card describe únicamente la exportación y el prefill de la caché KV.

## Capacidades

- Generación de texto autoregresiva en el navegador mediante WebGPU, sin servidor backend.
- Asistencia contextual sobre la API de Makie.jl y su documentación, gracias a la caché KV precalculada con 154.434 tokens del ecosistema Makie.
- Razonamiento y generación de código en el dominio de Julia y visualización científica, heredados del modelo base Qwen3.5-2B.
- Ejecución con verificación de integridad de pesos por SHA-256 en cada fragmento solicitado.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistencia interactiva en documentación de Makie.jl: un desarrollador que escribe código de visualización en Julia puede consultar la API de Makie directamente en el navegador, con la caché KV precalculada que cubre 154.434 tokens de documentación, reduciendo la latencia del primer token.
- Exploración de gráficos científicos sin conexión: al ejecutarse en WebGPU, el modelo funciona en el cliente y permite a investigadores consultar ejemplos de Makie en entornos con conectividad limitada o requisitos de privacidad.
- Prototipado de asistentes de código en el navegador: integración en editores web o notebooks basados en navegador para generar fragmentos de código Julia con `Makie` y `CairoMakie`, aprovechando la cuantización Q4_K para reducir el uso de memoria.
- Demostraciones educativas de inferencia local: útil para enseñar cómo funciona un transformer cuantizado y una caché KV precalculada en un entorno WebGPU, con verificación de integridad de pesos como ejemplo de buenas prácticas.
- Herramientas de documentación aumentada: un sitio web de documentación de Julia puede incorporar el modelo para responder preguntas sobre Makie sin enviar datos del usuario a un servidor externo.
- Evaluación de despliegue WebGPU en producción: sirve como referencia para medir latencia, throughput y consumo de memoria de un modelo de 2B cuantizado a Q4_K ejecutándose en el navegador con caché KV de 154.434 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,1 GB, y la cuantización Q4_K de un modelo de 2B sugiere un uso de memoria en el rango de 1,5 a 2,5 GB para pesos, más la caché KV en FP16 para 154.434 tokens (que puede ser considerable y depende de la configuración de cabezas y dimensiones del modelo base).
- GPU recomendadas: no disponible en la información proporcionada. Al ejecutarse vía WebGPU, requiere un navegador con soporte WebGPU (Chrome, Edge, etc.) y una GPU compatible con esa API.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por el tamaño del modelo base (2B) y la cuantización Q4_K, es plausible en GPUs de consumo con soporte WebGPU, pero no hay datos oficiales.
- Opciones de despliegue: MantleToolbox con WebGPU en navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta exportación concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.5-2B for Makie Lab (esta ficha) | 2B | 154.434 tokens de caché KV precalculada | Q4_K + KV FP16 | Apache-2.0 | WebGPU en navegador (MantleToolbox) |
| Qwen3.5-2B (modelo base) | 2B | no disponible | no disponible | Apache-2.0 | Múltiples (transformers, etc.) |
| Alternativas de 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni de otros modelos comparables en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de datos de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni evaluación de calidad; al ser una exportación del modelo base, hereda los sesgos y limitaciones de Qwen3.5-2B, que no se detallan en la información disponible.
- La caché KV precalculada está ligada a la documentación de Makie.jl en un commit concreto (`3f107ca315939b259b876db20dc494688d591900`); si la documentación cambia, la caché puede quedar desactualizada.
- El modelo está pensado para WebGPU en navegador; no se documentan rutas de despliegue en servidor (vLLM, TGI, llama.cpp) para esta exportación.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe sin consultar el modelo base.
- La licencia Apache-2.0 permite uso comercial del modelo, pero la documentación de Makie incluida está bajo MIT, lo que debe respetarse al redistribuir los assets.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- La verificación SHA-256 de los fragmentos de pesos es una medida de integridad, pero no garantiza que el modelo se haya evaluado frente a ataques de manipulación en el manifiesto del grafo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimSimDanDan/qwen3.5-2b-makie-lab
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación de Makie.jl (commit referenciado): https://github.com/MakieOrg/Makie.jl/tree/3f107ca315939b259b876db20dc494688d591900/docs/src
