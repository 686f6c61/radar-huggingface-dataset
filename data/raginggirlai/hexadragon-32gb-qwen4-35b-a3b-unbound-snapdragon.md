# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon

## Resumen

HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon es una cuantización GGUF del modelo base nokeepai/Qwen4-35B-A3B-Unbound (liberado por nokeep), un Qwen4-35B-A3B sin salvaguardas de tipo MoE con 35.000 millones de parámetros totales y 3.000 millones activos. La ficha la publica RagingGirlAI dentro del proyecto HexaDragon, cuyo objetivo declarado es ejecutar modelos grandes en dispositivos Snapdragon con poca memoria, tanto en Linux como en Windows sobre ARM64.

El paquete se distribuye como archivos GGUF para llama.cpp (revisión b13489 o superior) en cuantización Q4_K_M y está pensado para equipos con 32 GB de RAM. Incluye un proyector de visión (mmproj en Q8_0, 0,6 GB) que habilita la modalidad image-text-to-text, y un modelo borrador MTP de 1,1 GB para decodificación especulativa. La parte principal ocupa 20,5 GB y la tabla de n-gramas 11,5 GB, que debe permanecer en SSD mediante la opción `--lazy-mode on` en lugar de cargarse en memoria.

La relevancia inmediata es práctica: demuestra una ruta de despliegue de un MoE multimodal y sin filtros en hardware ARM de consumo, con cuantización generada mediante un proceso de mejora recursiva automatizada (RSI-80) y con un motor propio (HexaDragon) que combina CPU, NPU y GPU. La licencia es Apache 2.0, pero el modelo es uncensored y carece de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4; transformer con soporte MTP para decodificación especulativa |
| Parametros totales | 35B (35.000 millones; 55.518.065.792 pesos reportados en metadatos del Hub para el pack) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q4_K (borrador MTP), Q8_0 (proyector visual) |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, b13489 o superior); 4 archivos: 2 shards del modelo, mmproj y draft MTP |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B de arquitectura mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste de cómputo por paso frente a un denso de tamaño equivalente. Sobre esa base, el paquete añade dos piezas clave: un proyector multimodal (mmproj en Q8_0) para entrada de imagen acompañada de texto, y un modelo borrador MTP (multi-token prediction) de 1,1 GB que se usa con `--spec-type draft-mtp` para decodificación especulativa, acelerando la generación al proponer varios tokens que el modelo principal verifica.

La cuantización es obra de RagingGirlAI y se generó con una receta procedente de un proceso de mejora recursiva (RSI-80) en la que un agente construye una versión, la evalúa y produce la siguiente; según la model card, esa receta se obtuvo con Qwen4-35B-A3B Chiseled y se aplicó aquí sin un ciclo RSI propio, con verificaciones breves. No se documentan en la información disponible los datos de entrenamiento del base (número de tokens, composición del corpus) ni si hubo RLHF o DPO; el etiquetado "uncensored" indica que se retiraron o no se aplicaron mecanismos de rechazo. Tampoco hay detalle publicado sobre atención lineal u otras innovaciones del base.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y otros idiomas (etiqueta multilingual).
- Entrada multimodal imagen-texto mediante el proyector mmproj en Q8_0.
- Generación de código y tareas de ingeniería compatibles con agentes de programación (la model card menciona su uso desde OpenCode, Claude Code y Codex).
- Decodificación especulativa con borrador MTP para reducir latencia de generación.
- Ejecución optimizada por bloques de expertos: 3B activos de 35B permiten un rendimiento alto por token en hardware limitado.
- Respuestas sin filtros de contenido (uncensored) orientadas a contenido no restringido.
- Funcionamiento offline en dispositivo ARM64 con llama.cpp; inferencia en el Hub marcada como `inference: false`.
- Tool calling y function calling: no confirmado en la información disponible; el base Qwen4 suele soportar agentes, pero no hay dato en esta ficha.

## Casos de uso

- Asistente de código en un portátil Snapdragon X: usar llama-server con el borrador MTP y 32K de contexto para autocompletado y refactorización local sin conexión, aprovechando que solo 3B de parámetros están activos.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés y chino con 32K de contexto en un equipo de 32 GB, sin depender de la nube.
- Análisis de capturas de pantalla y documentos escaneados: el proyector mmproj permite pasar una imagen (factura, captura de error, diagrama) junto a una pregunta y obtener texto estructurado.
- Agentes de desarrollo integrados en el IDE: la model card proporciona un prompt listo para que Claude Code, OpenCode o Codex verifiquen el dispositivo, elijan entre 8/16/32 GB e instalen el modelo y el motor.
- Generación de contenido sin restricciones temáticas: casos editoriales o de investigación donde los filtros de seguridad de modelos alineados bloquean peticiones legítimas, asumiendo los riesgos de respuestas ofensivas o erróneas.
- Prototipado de visión por computador en borde: clasificación o descripción de imágenes en campo con un dispositivo ARM64 sin conexión, con el proyector Q8_0 de 0,6 GB.
- Educación y experimentación con decodificación especulativa: el paquete incluye el borrador MTP y los comandos para medir el efecto del draft model sobre el throughput.
- Motor de inferencia híbrido CPU+NPU+GPU: usar el engine-omarchy (Linux, Omarchy) o engine-windows para explotar los tres aceleradores del Snapdragon X y medir latencias en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones realizadas corresponden a la build RSI-80 del modelo Chiseled y que este Unbound solo se verificó brevemente, sin cifras públicas en la ficha.

## Requisitos de hardware

- RAM: 32 GB para esta versión; existe una variante de 16 GB en el mismo repositorio de autor. La tabla de n-gramas (11,5 GB de los 33,7 GB del paquete) debe permanecer en SSD con `--lazy-mode on`.
- GPU/NPU: el motor HexaDragon está diseñado para Snapdragon X con 32 GB y usa CPU, NPU y GPU simultáneamente; la versión Windows se probó en un Snapdragon X2 Elite Extreme de 48 GB.
- CPU: GGUF estándar, ejecutable también en x86-64 con llama.cpp; no hay datos de rendimiento en esa plataforma.
- Despliegue: llama-server (llama.cpp b13489+), engine-omarchy (Linux/Omarchy) y engine-windows (código fuente); también se recomienda el motor ToRc de github.com/Rendeverance/ToRc como opción más amigable.
- Comando de referencia: `llama-server -m <main.gguf> --mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf -md mtp-*.gguf --spec-type draft-mtp -c 32768 --load-mode none --lazy-mode on`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon | 35B MoE (3B activos) | 32K | Imagen+texto | Apache 2.0 | GGUF Q4_K_M + MTP + mmproj, optimizado para Snapdragon |
| HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon | 35B MoE (3B activos) | No disponible | Imagen+texto | Apache 2.0 | Variante más comprimida del mismo autor para 16 GB |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B MoE (3B activos) | No disponible | Imagen+texto | Apache 2.0 | Mismo proyecto, fue el que originó la receta RSI-80 |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B MoE (3B activos) | No disponible | Texto | No disponible en esta ficha | Sin cuantizar; requiere mucho más memoria |

Alternativas de otros laboratorios no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored sin salvaguardas: la propia model card advierte de que las respuestas pueden ser incorrectas, ofensivas o dañinas; no debe exponerse directamente a usuarios finales sin capa de moderación.
- Riesgo de alucinación elevado en un modelo reducido (Q4_K_M) y sin alineación de seguridad.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos base; el autor indica que la verificación fue breve y que no hay benchmarks propios.
- El paquete requiere 32 GB de RAM; en máquinas más pequeñas hay que descargar la variante de 16 GB del mismo autor.
- La utilidad del motor HexaDragon está limitada a Snapdragon X (ARM64); la versión Windows existe solo como código fuente y se probó en 48 GB, no en 32 GB.
- La tabla de n-gramas debe residir en SSD; cargarla en RAM puede superar la memoria disponible.
- La salida multimodal depende de un proyector Q8_0 de 0,6 GB, con posibles pérdidas de interpretación de imágenes.
- La etiqueta `multilingual` no especifica idiomas más allá de inglés y chino; la calidad en español no está documentada.
- La cabecera de la model card contiene etiquetas think habituales en modelos de razonamiento; no hay descripción de un modo thinking explícito en la información disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo base (nokeepai/Qwen4-35B-A3B-Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo Chiseled (origen de la receta RSI-80): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/LICENSE
- Créditos: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/NOTICE
- Motor HexaDragon Linux: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy
- Motor HexaDragon Windows: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-windows
- ToRc (motor alternativo): https://github.com/Rendeverance/ToRc
- Omarchy: https://omarchy.org
- Hilo Reddit en r/snapdragon: https://www.reddit.com/r/snapdragon/comments/1ytybkd/uncensored_qwen435ba3b_for_snapdragon_devices/
- Perfil en Reddit de u/strawgodargument: https://www.reddit.com/user/strawgodargument/
