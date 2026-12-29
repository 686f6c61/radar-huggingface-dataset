# sangwan001/Wisp-2.1-1.5B-Pro-MLX-EAGLE3

## Resumen

Wisp-2.1-1.5B-Pro-MLX-EAGLE3 es una edición cuantizada en 8 bits para MLX del modelo Wisp-2.1-1.5B-Pro, un modelo de autocompletado de código especializado en rellenado de huecos (fill-in-the-middle) diseñado para su integración en editores sobre Apple Silicon. El artefacto lo publica el usuario sangwan001 sobre el modelo de philipjohnbasile, derivado a su vez de Qwen2.5-Coder-1.5B, destilado de Qwen2.5-Coder-32B (Apache-2.0).

El modelo resuelve el problema de latencia en completado de código en el editor: combina un tronco transformer de 1,5B parámetros con un borrador EAGLE-3 v2 que permite decodificación especulativa sin pérdida, reduciendo la latencia media de pulsación en 30,4 ms (p50) y 74,4 ms (p95), con una aceleración de 1,65x respecto a la decodificación autorregresiva del propio modelo. La cuantización a 8 bits reduce el paquete a 1,64 GB, lo que lo hace desplegable en portátiles Apple con memoria unificada.

Su relevancia radica en que empaqueta destilación de un profesor de 32B, cuantización MLX de 8 bits y decodificación especulativa EAGLE-3 en un único artefacto con 13/13 puertas de certificación superadas según el autor, con un 90% de pass@1 ejecutable en su Tier-2A y un 37,99% de coincidencia exacta en FIM ciego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (tronco "Pure-FA") con borrador EAGLE-3 v2 especulativo |
| Parametros totales | 1,5B (según nombre del modelo; no verificado en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX-8bit) |
| Idiomas soportados | Código (etiqueta `code`; benchmarks declaran 8-11 lenguajes) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El tronco es un transformer de la familia Qwen2 de 1,5B parámetros, destilado a partir de Qwen2.5-Coder-32B (Apache-2.0) sobre un único Mac según la model card. Sobre ese tronco se acopla un borrador EAGLE-3 v2 de "Pre-Norm 3-Tap" que genera borradores de 3 tokens más una segunda rama raíz dentro de una pasada de verificación `T=5` (`TREE_5_T5`), logrando decodificación especulativa sin pérdida: el autor declara 0 conflictos de paridad voraz sobre 1.189 comprobaciones. La versión publicada aquí aplica cuantización MLX de 8 bits al conjunto, con una tasa de descarga de pesos de 1,64 GB.

El entrenamiento está orientado a rellenado de huecos en código (FIM) con formatos PSM y SPM, que el modelo soporta. La model card no detalla el volumen de tokens de entrenamiento ni composición del dataset; los benchmarks usados son propios del autor (conjunto "Wisp Blind Tier-1 Repo-Context FIM", posterior a 2026-06-01, con 566 muestras, 30 repositorios y 11 lenguajes).

## Capacidades

- Generación y autocompletado de código con relleno de huecos (FIM) en formato PSM y SPM.
- Predicción especulativa de baja latencia mediante borrador EAGLE-3 v2, con parada automática.
- Completado con contexto de repositorio (repo-context FIM).
- Soporte multilingüe de programación: los benchmarks cubren 8 a 11 lenguajes (Rust, por ejemplo, aparece certificado).
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de ejecución de código completado verificada en Tier-2A (90% pass@1 sobre 80 muestras).
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Autocompletado en el editor sobre macOS: el modelo se integra como motor de ghost-text en editores tipo VS Code o Neovim sobre Apple Silicon; la latencia de pulsación en caliente de 30,4 ms (p50) queda por debajo del umbral de 50 ms percibido como instantáneo.
- Relleno de huecos en repositorios existentes: el soporte FIM con contexto de repositorio permite completar funciones entre código ya escrito, con formatos PSM y SPM que se mapean directamente al protocolo de servidores de lenguaje.
- Relleno entre firmas y cuerpos en pipelines de generación de código: con 90% pass@1 en Tier-2A ejecutable, el modelo es apto para tareas de código autoevaluable en CI donde el test verifica el fragmento generado.
- Servidores de completado local en desarrollo: los 1,64 GB de pesos y MLX permiten servir el modelo desde un Mac portátil sin conexión a un backend remoto.
- Prototipado de decodificación especulativa: quien quiera experimentar con EAGLE-3 sobre Apple Silicon encuentra aquí un paquete de referencia con 1,64x de aceleración sobre la decodificación autorregresiva del propio modelo.
- Educción y reproducción de destilación: al derivar de Qwen2.5-Coder-1.5B y estar bajo Apache-2.0, el artefacto sirve para comparar calidad frente al modelo padre y al profesor de 32B en el mismo hardware.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados independientemente):

| Métrica | Valores | Observaciones |
|---|---|---|
| Exact Match FIM ciego (PSM/SPM mixto, MLX-8bit) | 37,99% | n=566, 30 repos, 11 lenguajes |
| Exact Match FIM (orden SPM con caché caliente) | 40,64% | Idem |
| Pass@1 ejecutable Tier-2A | 90,0% | n=80, 8 lenguajes; el autor lo posiciona 1º de 19 modelos probados |
| Pass@1 Tier-2B en repositorios reales | 12,5% | n=240, 8 lenguajes |
| Latencia de pulsación p50 en caliente (M5 Max, EAGLE-3 v2) | 30,41 ms | p95 de 74,4 ms; 1,65x frente a AR propio |

## Requisitos de hardware

- El paquete de pesos ocupa 1,64 GB (tamaño del repo 1,7 GB), por lo que el espacio de memoria unificado debe contemplar además el KV-cache y el borrador EAGLE-3; la memoria total con contexto largo no se especifica en la información disponible.
- Diseñado para Apple Silicon (etiqueta `apple-silicon`); el benchmark de latencia se midió en un M5 Max.
- Cabe en GPU de consumo por tamaño, pero el formato de pesos es MLX y no está en GGUF, por lo que la ejecución en GPUs NVIDIA o AMD no está soportada de forma documentada.
- Opciones de despliegue: MLX (librería declarada `mlx`); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 30,41 ms y p95 de 74,4 ms en caliente; 41,2 ms en archivos de 3K tokens según la figura de la model card; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-MLX-EAGLE3 | 1,5B | No disponible | 37,99% EM ciego; 90,0% Tier-2A | Apache-2.0 | Hugging Face (safetensors MLX) |
| Qwen2.5-Coder-1.5B (modelo padre) | 1,5B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| JetBrains Mellum-4B | ~4B (según la figura del autor) | No disponible | No disponible | No disponible | No disponible |
| Qwen-7B | ~7B (según la figura del autor) | No disponible | No disponible | No disponible | No disponible |
| DeepSeek-V2-Lite 16B | ~16B (según la figura del autor) | No disponible | No disponible | No disponible | No disponible |

La model card aporta latencias comparadas en M5 Max: Wisp 30,4 ms frente a 51,6 ms de Qwen2.5-Coder-1.5B, 90,9 ms de DeepSeek-16B, 229,5 ms de Mellum-4B y 252,1 ms del profesor de 32B. No se aportan datos de calidad comparativos con esas alternativas en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son todos del propio autor y figuran como no verificados (`verified: false`); el conjunto de evaluación es propio ("Wisp Blind Tier-1 Repo-Context FIM"), lo que dificulta comparar con publicaciones independientes.
- Pass@1 en repositorios reales (Tier-2B) cae a 12,5%, lo que indica degradación notable fuera de tareas de un solo archivo.
- Soporte de idioma limitado a código; no hay evaluación de texto natural ni multilingüe en la información disponible.
- Requiere Apple Silicon con MLX; no hay evidencia de portabilidad a CUDA ni a formatos GGUF.
- Riesgo de alucinación en autocompletado: el modelo puede generar APIs, importaciones o firmas inexistentes; el autor no documenta medidas de filtrado más allá del benchmark.
- El borrador EAGLE-3 v2 solo es válido con la decodificación especulativa del mismo paquete; no se garantiza que funcione con otras configuraciones de inference.
- La longitud de contexto no está especificada, lo que impide planificar integraciones con ventanas de repositorio grandes.
- Licencia Apache-2.0, compatible con uso comercial, pero se hereda de Qwen2.5-Coder; conviene conservar los avisos de licencia de las obras derivadas.
- El modelo base es un artefacto de cuantización; el autor original del paquete (philipjohnbasile) no coincide con el publicador (sangwan001), por lo que la trazabilidad de esta edición concreta es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangwan001/Wisp-2.1-1.5B-Pro-MLX-EAGLE3
- Modelo base (BF16): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Edición MLX original: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Qwen2.5-Coder-32B (profesor): https://huggingface.co/Qwen/Qwen2.5-Coder-32B
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Colección Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Sitio del laboratorio: https://wisp.science/
- Página de modelos: https://wisp.science/models/
