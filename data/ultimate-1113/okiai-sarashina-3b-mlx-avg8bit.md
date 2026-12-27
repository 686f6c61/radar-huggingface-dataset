# ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg8bit

## Resumen

OkiAI-Sarashina-3B-MLX-Avg8bit es una cuantización de 8 bits en formato MLX del modelo OkiAI-Sarashina-3B, desarrollado por el usuario ultimate-1113 sobre la base de sbintuitions/sarashina2.2-3b-instruct-v0.1 (3.355.609.600 parámetros). Su propósito es responder preguntas breves en japonés, una a una, sobre la wiki ficticia «Wplace Oki-no-Tori-shima». Funciona íntegramente en local una vez descargado, sin búsqueda en la wiki ni adaptadores externos durante la inferencia.

La relevancia de esta versión reside en su compresión: combina cuantización affine de 6 y 8 bits con tamaños de grupo variables (32, 64 y 128) elegidos por capa, preservando las capas de normalización en BF16, lo que da un promedio de 7,999908 bits por parámetro y un archivo `model.safetensors` de 3.355.656.008 bytes. Está orientado a Apple Silicon (aunque la validación se realizó con MLX para Linux y CUDA, no con Metal en Mac).

Advertencia importante: el modelo contiene información de una wiki ficticia y puede afirmar datos no presentes en los artículos o confundir fechas y nombres de empresas; no es apto para verificar hechos del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags; detalles internos no disponibles) |
| Parametros totales | 3.355.609.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 6 y 8 bits con grupos de 32, 64 y 128; capas de normalización en BF16; promedio 7,999908 bits |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), 3.355.656.008 bytes en `model.safetensors` |

## Arquitectura y entrenamiento

Se trata de un ajuste fino por QLoRA (rango 32, alpha 64) sobre sbintuitions/sarashina2.2-3b-instruct-v0.1, con los pesos actualizados fusionados en los pesos base antes de la cuantización. El entrenamiento utilizó las 469 entradas de la wiki Wplace Oki-no-Tori-shima disponibles el 27 de diciembre de 2026: dos pasadas sobre el texto del cuerpo y quince pasadas sobre preguntas y respuestas extraídas textualmente del original. El conjunto de QA se generó mediante preguntas sintéticas asistidas por IA, reglas basadas en tablas del texto original y revalidación de candidatos; de 18.132 preguntas verificadas se emplearon 17.413. No hubo revisión humana completa del conjunto.

El tokenizador es el Unigram original de Sarashina (`tokenizer.json`). La cuantización emplea el esquema affine de MLX con configuración por capa registrada en `config.json`. No se distribuyen la wiki, el conjunto de QA ni los registros de entrenamiento, aunque el modelo puede reproducir fragmentos de las representaciones aprendidas. No se ha verificado que funcione con Metal en macOS usando su librería nativa.

## Capacidades

- Generación de texto en japonés orientada a preguntas y respuestas breves, una por turno.
- Respuesta basada exclusivamente en conocimiento adquirido durante el entrenamiento, sin recuperación externa.
- Conversación de un solo turno: la model card indica que no se usa historial, por lo que cada consulta debe incluir el nombre de la entidad y el año.
- Ajuste a formatos tabulares presentes en la wiki (fechas, nombres de empresas y entidades locales).
- Generación greedy hasta 96 tokens con temperatura 0.
- No dispone (según la información disponible) de tool calling, capacidades de agente, visión, audio ni multilingüismo fuera del japonés.

## Casos de uso

- Consulta de la wiki Wplace Oki-no-Tori-shima en local: desplegar el modelo en un equipo con Apple Silicon o GPU con MLX para responder preguntas factuales de los artículos sin conexión ni indexación externa.
- Asistente de enciclopedia ficticia: integrarlo en una interfaz de chat que formule una pregunta cerrada por turno, incluyendo nombre de entidad y año, con `temp=0` para maximizar la fidelidad al original.
- Banco de pruebas de cuantización: comparar las métricas de coincidencia exacta con la wiki entre las versiones BF16, MLX 8 y MLX 4 bits para validar esquemas de cuantización por capa.
- Educación e investigación sobre técnicas de ajuste: usar el modelo como referencia reproducible de QLoRA (rango 32, alpha 64) sobre sarashina2.2-3b-instruct para estudiar el efecto de repetir el dominio dos veces y el QA quince veces.
- Evaluación de alucinación en dominios ficticios: medir la tasa de afirmaciones inexactas sobre una base documental corta y controlada, útil para diseñar evaluaciones de robustez.
- Aplicaciones de nicho en japonés: prototipos de contestador automático para preguntas concretas sobre un corpus cerrado (por ejemplo, horarios o datos de tablas), aprovechando la ausencia de dependencias externas.
- Aprendizaje de cuantización MLX: partiendo del repositorio, reutilizar el pipeline de cuantización affine de 6/8 bits con grupos variables como ejemplo reproducible para modelos de ~3B parámetros.

## Benchmarks y rendimiento

La model card publica un recuento de respuestas idénticas carácter a carácter con la wiki (incluyendo diferencias de espaciado y notación), con decodificación greedy hasta 96 tokens:

| Formato | Oral 100 preguntas | Parafraseo 235 preguntas | Hechos de validación 335 preguntas | Artículos excluidos del QA 149 preguntas |
|---|---:|---:|---:|---:|
| BF16 fusionado | 79 | 234 | 91 | 23 |
| MLX 8 bits | 79 | 233 | 91 | 23 |

El conjunto «oral» contiene una pregunta por cada uno de los 100 artículos aprendidos, formulada de otra manera. El de paráfrasis mantiene los hechos en entrenamiento y excluye la formulación. El de hechos de validación excluye del QA las preguntas correspondientes. El último excluye artículos completos del QA, aunque el cuerpo de todos ellos sí se usó en el entrenamiento. La propia tarjeta advierte de que las diferencias de pocas preguntas no indican necesariamente generalización.

No se han publicado resultados de benchmarks en la informacion disponible además del conjunto anterior.

## Requisitos de hardware

- VRAM estimada: con 3,4 GB de `model.safetensors` en 8 bits, el peso ocupa ~3,2 GiB; en inferencia hay que sumar caché KV y estado del modelo. No hay contextos ni throughput estimados en la documentación.
- GPU/Aceleradores recomendados: Apple Silicon (MLX esperado), Linux con MLX y CUDA (configuración con la que se validó), aunque las pruebas no cubrieron Metal.
- Cabe en GPU de consumo: probablemente sí en GPUs con 8 GB o más y en Apple Silicon con memoria unificada ≥ 8 GB, teniendo en cuenta el overhead de MLX y tokenizador.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `mlx` 0.33.0 y los paquetes `transformers==5.27.1`, `tokenizers==0.23.3`, `sentencepiece==0.2.3`. Para otros formatos existen los repositorios hermanos GGUF (media 4 y 8 bits) y MLX 4 bits.
- Latencia y throughput: no disponibles; la API de `mlx_lm.generate` con `max_tokens=96` y muestreo `temp=0` indica una salida controlada y corta.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OkiAI-Sarashina-3B-MLX-Avg8bit | 3,35B | MLX affine 6/8 bits (media 8) | No disponible | MIT | Repo HF |
| OkiAI-Sarashina-3B (BF16) | 3,35B | BF16 completo | No disponible | MIT | Repo HF |
| OkiAI-Sarashina-3B-MLX-Avg4bit | 3,35B | MLX media 4 bits | No disponible | MIT | Repo HF |
| OkiAI-Sarashina-3B-Avg-GGUF | 3,35B | GGUF media 4/8 bits | No disponible | MIT | Repo HF |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 (base) | ~3B | Sin cuantizar | No disponible | No disponible en el extracto | Repo HF |

Los cuatro repositorios hermanos comparten base, datos y licencia; las diferencias son de formato y pérdida de precisión en las métricas de coincidencia con la wiki, donde MLX Avg8 cerca de BF16 (79, 233, 91, 23 frente a 79, 234, 91, 23).

## Limitaciones y advertencias

- Contiene información ficticia; no debe usarse para verificar hechos del mundo real.
- Puede afirmar contenidos ausentes en los artículos o confundir fechas y nombres de empresas.
- El conocimiento está congelado a la wiki del 27 de diciembre de 2026; las actualizaciones no se reflejan automáticamente.
- Sin gestión de contexto multirrurno: no se usa historial; las consultas deben autocompletarse con entidad y año.
- El conjunto de QA se elaboró con asistencia de IA y no fue revisado íntegramente por personas; quedan errores potenciales en el corpus de entrenamiento.
- No se ha validado en Metal (macOS) pese a ser un formato MLX; la validación se realizó en Linux con CUDA.
- La cuantización affine de 6 bits en algunas capas y la mezcla de tamaños de grupo introduces pequeñas pérdidas frente a BF16 (una respuesta menos en el conjunto de 235 paráfrasis).
- Unifican dependencias específicas (versiones de `mlx-lm` y `transformers`); no hay garantías de compatibilidad con versiones posteriores.
- Licencia MIT declarada, pero no se han adjuntado en el extracto el archivo `LICENSE-Sarashina.txt` ni los términos finales del repositorio base.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg8bit)
- [Versión BF16 fusionada](https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B)
- [Versión estándar MLX 8 bits](https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit)
- [GGUF media 4 y 8 bits](https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-Avg-GGUF)
- [MLX media 4 bits](https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg4bit)
- [Modelo base sbintuitions/sarashina2.2-3b-instruct-v0.1](https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1/tree/796f0837319e8a52dce4e1cf65cfc642de7697d3)
- Licencias y sumas de comprobación referenciadas en el repositorio: `./LICENSE`, `./LICENSE-Sarashina.txt`, `./SHA256SUMS`
