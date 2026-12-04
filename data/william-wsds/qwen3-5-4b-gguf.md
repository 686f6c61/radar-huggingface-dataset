# William-WSDS/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es una conversión a formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario William-WSDS para su uso dentro del sistema operativo embraOS (Ward Software Defined Systems LLC). No se trata de un modelo nuevo ni de un fine-tune: es el modelo original de Qwen convertido con llama.cpp 1.0.0 y cuantizado a Q4_K_M, sin matriz de importancia ni cambios en la plantilla de chat. El paquete incluye además un proyector multimodal en F16 (mmproj) que permite la entrada de imágenes.

El modelo base tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y una ventana de contexto de 262.144 tokens, según declara el autor de la conversión. La arquitectura subyacente es la de Qwen3.5, con un bloque de predicción de múltiples tokens (nextn_predict_layers) que llama.cpp 1.0.0 no utiliza. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia es práctica: ofrece una ruta reproducible y verificada por sha256 para ejecutar un modelo multimodal de 4B con contexto muy largo en CPU mediante llama.cpp, orientada a despliegues nativos dentro de embraOS. La información pública disponible sobre el modelo base en esta ficha es limitada, por lo que muchos datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con proyector de visión tipo qwen3vl_merger; incluye bloque nextn_predict_layers = 1 (no usado por llama.cpp 1.0.0) |
| Parametros totales | 4.326.350.848 (modelo base); archivo Q4_K_M de 2.815.884.544 bytes |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo); proyector en F16 (existe una revisión previa en BF16 en el historial) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de aproximadamente 4,3 mil millones de parámetros que procesa texto e imágenes. La conversión conserva la plantilla de chat original y no aplica fine-tuning ni matriz de importancia. El archivo GGUF contiene 393 tensores: 174 en Q4_K (1.555 MiB), 35 en Q6_K (1.117 MiB) y 184 en F32 (4 MiB). El proyector contiene 298 tensores: 100 en F16 (631 MiB) y 198 en F32 (10 MiB), con tipo `qwen3vl_merger`; llama.cpp 1.0.0 procesa imágenes a través de él, pero no vídeo.

Una decisión técnica destacable es el uso de F16 en lugar de BF16 para el proyector: llama.cpp 1.0.0 tiene código vectorial F16 tanto en Arm como en x86, pero BF16 solo en x86, y con BF16 la codificación de una imagen tardaba entre 11 y 14 minutos en cuatro núcleos de Apple Silicon. El coste de precisión es mínimo: 182.092 de los 333.514.240 valores del proyector (0,05 %) difieren entre ambos formatos, con una diferencia máxima de 3e-8. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector F16.
- Ventana de contexto de 262.144 tokens, adecuada para documentos y conversaciones muy largas.
- Soporte de modo thinking, según la model card de Qwen (etiquetas think).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.
- Procesamiento de vídeo: no soportado por llama.cpp 1.0.0 con este proyector.

## Casos de uso

- Asistente conversacional local en CPU: el modelo corre con llama.cpp integrado en embraOS sobre el procesador de la máquina, sin GPU, lo que lo hace adecuado para equipos sin acelerador dedicado.
- Análisis de documentos extensos: con 262.144 tokens de contexto se pueden cargar contratos, informes o bases de código completas en una sola pasada sin truncar.
- Procesamiento de imágenes en local: el proyector F16 permite describir, resumir o extraer información de capturas, diagramas o fotografías, con la limitación de que cada imagen se codifica a 1.024 tokens exactos.
- Despliegue en entornos air-gapped: al ser archivos GGUF verificados por sha256 y empaquetados como modelo nativo del sistema, encajan en escenarios sin acceso a red ni a servicios en la nube.
- Prototipado de aplicaciones multimodales: sirve como backend ligero para probar pipelines image-text-to-text antes de escalar a modelos mayores.
- Integración en flujos de trabajo de escritorio: al ejecutarse con llama-server, puede exponerse como endpoint compatible y consumirse desde herramientas locales de automatización.
- Evaluación comparativa de cuantizaciones: el repositorio permite reproducir la conversión y comparar Q4_K_M con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo del modelo ocupa 2,82 GB y el proyector 0,67 GB; en total unos 3,5 GB de pesos, más overhead de contexto KV. Con 262.144 tokens de contexto el consumo de memoria crece de forma significativa y conviene reducirlo en equipos modestos.
- GPU: no se especifican GPU recomendadas; el diseño está orientado a ejecución en CPU mediante llama.cpp. Cualquier GPU compatible con llama.cpp (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no hay datos publicados de rendimiento.
- Consumer GPU: los pesos caben holgadamente en GPUs de consumo con 8 GB o más de VRAM; también caben en RAM de sistemas con 8 GB.
- Despliegue: llama.cpp 1.0.0 (llama-server), integración nativa en embraOS; otros runners compatibles con GGUF no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El único dato concreto es que la codificación de una imagen con el proyector en BF16 tardaba entre 11 y 14 minutos en cuatro núcleos de Apple Silicon; con F16 el autor indica que el problema se resuelve, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF (esta ficha) | 4,3 B | 262.144 | Apache-2.0 | GGUF Q4_K_M + mmproj F16 | Conversión comunitaria para embraOS; multimodal; sin benchmarks publicados |
| Qwen/Qwen3.5-4B (original) | 4,3 B | 262.144 | Apache-2.0 | safetensors (BF16) | Modelo base oficial; referencia de calidad y plantilla de chat |
| Otras cuantizaciones GGUF del mismo base | 4,3 B | 262.144 | Apache-2.0 | GGUF (varias) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Son archivos modificados: la conversión y la cuantización pueden alterar el comportamiento y reducir la precisión respecto al modelo original. El equipo de Qwen no ha probado ni respaldado estos archivos.
- El proyector en F16 no puede representar los valores más pequeños de BF16; el 0,05 % de sus valores difieren, con un error máximo de 3e-8.
- El bloque nextn_predict_layers se incluye en el archivo pero llama.cpp 1.0.0 no lo utiliza, por lo que la decodificación especulativa implícita del modelo no se aprovecha.
- No hay soporte de vídeo con este proyector en llama.cpp 1.0.0.
- Cada imagen se codifica a exactamente 1.024 tokens (image-min-tokens e image-max-tokens), lo que limita el detalle fino en imágenes complejas.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos del modelo base no cuantificados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado al equipo de Qwen; dentro de embraOS los archivos se rigen por la sección 5 y el anexo A de la licencia de embraOS.
- El modelo base no ha sido validado de forma independiente en esta ficha; los datos de arquitectura y entrenamiento del original no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/William-WSDS/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
- Licencia de embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS/blob/main/LICENSE
- Revisión previa con proyector BF16: https://huggingface.co/William-WSDS/Qwen3.5-4B-GGUF/tree/a4d3a4d917bbbae2cf19f932cce4da64938117d2
