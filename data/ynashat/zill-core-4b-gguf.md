# ynashat/Zill-Core-4B-GGUF

## Resumen

Zill Core 4B es un ajuste fino (fine-tune) de Huihui-Qwen3.5-4B-abliterated, que a su vez deriva de Qwen3.5-4B de Alibaba. Lo desarrolla el usuario ynashat y está orientado al árabe egipcio, con soporte secundario de inglés. No se entrena desde cero: parte de los pesos del modelo base y aplica un ajuste adicional con datos mayoritariamente sintéticos generados y filtrados con un modelo Gemma 4.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M (versión v0.9 beta) y ocupa 2,7 GB en el repositorio, lo que lo hace apto para ejecución local en dispositivos con recursos limitados, incluidos móviles según la model card. Su propuesta diferencial es el razonamiento en árabe: según las pruebas propias del autor, el porcentaje de "thinking" escrito en árabe pasa del 0,5 % en el modelo base al 99,6 % en Zill Core 4B.

Es relevante porque cubre un nicho poco atendido (razonamiento y matemáticas en árabe egipcio con un modelo de 4B parámetros), aunque se trata de una versión beta con limitaciones explícitas de fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Árabe (variante egipcia) e inglés (`ar`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Zill Core 4B es un fine-tune de Huihui-Qwen3.5-4B-abliterated, un modelo de la familia Qwen3.5-4B de Alibaba. La model card no detalla la arquitectura interna más allá de indicar que no se entrena desde cero y que hereda la estructura del modelo base. El modelo base es una versión "abliterated", es decir, con las direcciones de rechazo reducidas, lo que implica que el ajuste parte de un modelo con menor tendencia a negarse a responder.

El entrenamiento utiliza en gran medida datos sintéticos, escritos y filtrados con un modelo Gemma 4. La model card no especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas de métrica poética presentes en los datos de entrenamiento provienen de MetRec (CC BY 4.0, Al-shaibani, Alyafeai y Ahmad, 2020). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés.
- Razonamiento matemático, con mejora reportada en matemáticas en árabe egipcio (85,3 frente a 74,1 del base en la prueba propia del autor).
- Razonamiento con etiquetas think, con el razonamiento interno escrito en árabe en el 99,6 % de los casos según las pruebas del autor.
- Selección de herramientas (tool calling) con una tasa de acierto reportada del 98,0 % frente al 83,0 % del base.
- Capacidad multilingüe limitada a árabe (egipcio) e inglés.
- Ejecución local sin conexión, incluida en dispositivos móviles según la model card.
- Capacidad de visión: no probada según el autor.

## Casos de uso

- Asistente conversacional en árabe egipcio para dispositivos móviles sin conexión: el modelo está pensado para ejecutarse localmente en formato GGUF Q4_K_M (2,7 GB), lo que permite integrarlo en aplicaciones móviles que funcionen sin red y respondan en dialecto egipcio.
- Tutoría de matemáticas en árabe: la mejora reportada en matemáticas en árabe egipcio (85,3 frente a 74,1 del base) lo hace adecuado para explicar problemas paso a paso a estudiantes que trabajen en dialecto egipcio.
- Agentes con tool calling: con una tasa de selección correcta de herramienta del 98,0 % en las pruebas del autor, puede integrarse en flujos donde el modelo deba elegir y llamar funciones (consultas a APIs, cálculos, recuperación de datos).
- Procesamiento de texto en árabe con razonamiento explícito: el 99,6 % de razonamiento en árabe permite usar las etiquetas think para depurar cadenas de razonamiento en aplicaciones educativas o de análisis.
- Prototipado rápido con llama.cpp/llama-server: el ejemplo de uso documentado (`llama-server -m Zill-Core-4B-Q4_K_M.gguf --jinja -c 4096`) facilita desplegar un servidor local compatible con endpoints para pruebas de concepto.
- Generación de contenido conversacional en inglés y árabe para aplicaciones de bajo presupuesto de cómputo: al ser un modelo de 4B cuantizado, puede servir en entornos con GPU modesta o solo CPU.

## Benchmarks y rendimiento

Datos de pruebas propias del autor (antes de la cuantización), comparando el modelo base con Zill Core 4B:

| Prueba | Base | Zill Core 4B |
|---|---|---|
| Matemáticas en árabe egipcio | 74,1 | 85,3 |
| Matemáticas en inglés | 86,4 | 88,4 |
| MMLU en árabe egipcio | 53,6 | 56,5 |
| Razonamiento escrito en árabe | 0,5 % | 99,6 % |
| Herramienta correcta elegida | 83,0 | 98,0 |

No se han publicado resultados de benchmarks estándar (MMLU global, HumanEval, GSM8K) en la información disponible; los datos anteriores son pruebas internas del autor sin metodología detallada.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,7 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria (pesos más overhead de contexto).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: llama.cpp / llama-server (documentado en la model card con `--jinja -c 4096`), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Zill Core 4B (GGUF) | ~4,2B | No disponible | Árabe egipcio + inglés, fine-tune | Apache-2.0 |
| Huihui-Qwen3.5-4B-abliterated (base) | ~4,2B | No disponible | Multilingüe general, sin rechazos | Apache-2.0 (heredada de Qwen) |
| Qwen3.5-4B | ~4B | No disponible | Multilingüe general | Apache-2.0 |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de otros modelos árabes de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es una versión beta y el autor advierte explícitamente de que inventa hechos: ante preguntas sobre libros inexistentes, nombró un autor en todas las pruebas realizadas. Hay que verificar nombres, fechas, libros e historia.
- Poemas e historias son débiles, y las explicaciones pueden contener pasos incorrectos, especialmente con el razonamiento desactivado.
- No identifica de forma fiable los metros de la poesía árabe (9 % de acierto en la prueba del autor).
- El modelo base tiene los rechazos reducidos (abliterated); la responsabilidad de uso recae en el desarrollador, y las aplicaciones públicas deben añadir sus propias salvaguardas.
- No es sustituto de consejo médico, legal o religioso.
- La entrada de imágenes no ha sido probada.
- El contexto efectivo no está documentado; el ejemplo de uso limita a 4096 tokens.
- Soporte de idiomas restringido a árabe (egipcio) e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/ynashat/Zill-Core-4B-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Referencia de MetRec (etiquetas de métrica poética, CC BY 4.0): Al-shaibani, Alyafeai y Ahmad, 2020 (sin URL en la información proporcionada)
