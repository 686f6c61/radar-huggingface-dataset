# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4 MLX 8-bit es una conversión cuantizada a 8 bits del modelo tencent/Hy4, un transformer de tipo Mixture of Experts (MoE) con 769.907.408.797 parámetros totales y 49.000 millones de parámetros activos por token. La conversión la firma Xylolabs, un tercero independiente del desarrollador original (Tencent), y su propósito es hacer el modelo ejecutable en hardware Apple Silicon mediante el framework MLX y la librería `mlx-lm`. El resultado es un repositorio de 828,7 GB que reproduce el modelo base en formato MLX listo para generación de texto.

El modelo base Hy4 resuelve el problema de servir un MoE de escala cercana al billón de parámetros manteniendo un coste de cómputo por token reducido gracias a sus 49B activos. Esta versión cuantizada añade una capa de compresión: el 8-bit reduce el peso en disco respecto a BF16 y conserva una fidelidad alta frente al original, con una divergencia KL de 0,038634 en WikiText-2 y un 94,118% de coincidencia top-1, según las métricas publicadas por el autor de la conversión.

La relevancia de esta ficha es doble: por un lado documenta una alternativa para ejecutar un modelo de frontera en estaciones de trabajo Mac con memoria unificada grande; por otro, advierte de que el tamaño real (828,7 GB) lo sitúa fuera del alcance de cualquier GPU de consumo y de la mayoría de configuraciones multigpu convencionales. Es, en la práctica, un artefacto para Mac Studio M5 Ultra con 512 GB de memoria unificada o para servidores Apple de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), código `hy_v4` |
| Parametros totales | 769.907.408.797 (~770B) |
| Parametros activos | 49B por token |
| Longitud de contexto | 16K (según la tabla de hardware del autor para la variante 4-bit; no se especifica para 8-bit) |
| Tipos de cuantizacion | 8-bit (esta versión); existe una variante 4-bit de 456,63 GB |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (etiquetada como `other` / `tencent-hy-license`) |
| Formato de pesos | safetensors en formato MLX; torre de visión y drafter DFly2 en archivos separados |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 es un transformer de tipo Mixture of Experts con 770B parámetros totales y 49B activos, lo que implica un enrutamiento disperso que activa solo una fracción de los expertos por token. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias; esos datos corresponden al modelo original y no se reproducen aquí. La arquitectura concreta se implementa en el archivo `hy_v4.py`, que incorpora código de Transformers y de mlx-lm según los avisos de licencia del repositorio.

La innovación técnica más destacable de esta conversión es la inclusión de un drafter DFly2 para decodificación especulativa, empaquetado como archivo separado y cargable mediante el módulo `dfly_v4` con la función `load_drafter`. La decodificación especulativa permite que un modelo pequeño proponga tokens que el modelo grande verifica en paralelo, reduciendo la latencia de generación sin alterar la distribución de salida. El autor publica además métricas de fidelidad de la cuantización frente a BF16, con divergencia KL y coincidencia top-1 sobre tres conjuntos (WikiText-2, chat y held-out).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-turno con ventana de contexto de 16K tokens (según la tabla de hardware publicada).
- Capacidades de visión: la torre de visión se distribuye como archivo separado, lo que sugiere soporte multimodal en el modelo base, aunque la model card no detalla su uso.
- Decodificación especulativa mediante el drafter DFly2, con API de streaming y estadísticas (`SpecStats`).
- Servido como API local mediante `mlx_lm.server`.
- Ejecución en modo chat interactivo mediante `mlx_lm.chat`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Inferencia local en Mac Studio de gama alta: con 512 GB de memoria unificada y el límite de memoria GPU de macOS elevado, el modelo puede cargarse y servirse localmente para prototipado y experimentación sin depender de la nube.
- Generación de texto bilingüe inglés-chino: útil para equipos que necesitan un único modelo que cubra ambos idiomas en tareas de redacción, resumen o traducción asistida.
- Servicio de API interna con `mlx_lm.server`: permite exponer el modelo como endpoint compatible con flujos de generación de texto en una red local, aprovechando la decodificación especulativa para reducir latencia.
- Investigación sobre cuantización: las métricas de KL y top-1 publicadas permiten estudiar el impacto de la cuantización 8-bit frente a BF16 en un MoE de gran escala.
- Evaluación de decodificación especulativa: el drafter DFly2 y la API `stream_generate` sirven para medir aceleraciones reales en hardware Apple.
- Procesamiento de documentos largos: con 16K de contexto puede resumir o extraer información de documentos técnicos de extensión media en inglés o chino.
- Experimentación multimodal: la torre de visión separada permite probar tareas de imagen-texto si se integra correctamente con el resto del pipeline.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (no benchmarks de capacidad como MMLU o HumanEval):

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 456,63 GB | 0,142528 | 88,549% | 0,193011 | 90,126% | 0,066185 | 92,363% |
| MLX 8-bit | 828,681 GB | 0,038634 | 94,118% | 0,119845 | 93,565% | 0,016506 | 96,088% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 828,7 GB en 8-bit; se requiere memoria unificada o VRAM agregada de al menos ese tamaño, más overhead para el contexto y el drafter.
- GPU recomendadas: no aplica en el sentido convencional; el formato MLX está pensado para Apple Silicon. La tabla del autor solo contempla Mac Studio M5 Max y M5 Ultra.
- ¿Cabe en GPU de consumo? No. Ni siquiera la variante 4-bit (456,63 GB) cabe en una RTX 4090 (24 GB) ni en configuraciones multigpu típicas de 4×80 GB.
- Configuraciones válidas según el autor: Mac Studio M5 Ultra con 512 GB de memoria unificada y 80 núcleos de GPU, con el límite de memoria GPU de macOS elevado, para la variante 4-bit con 16K de contexto. Para 8-bit no se indica una configuración válida en la tabla.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code`; comandos `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de aceleración del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | ~770B | 49B | 16K (según tabla) | MLX 8-bit | Tencent Hy License | Hugging Face, 453 descargas |
| tencent/Hy4 (base) | ~770B | 49B | no disponible | safetensors BF16 | Tencent Hy License | Hugging Face |
| Xylolabs/Hy4-MLX-4bit | ~770B | 49B | 16K | MLX 4-bit | Tencent Hy License | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Tamaño prohibitivo: 828,7 GB en 8-bit lo excluyen de cualquier GPU de consumo y de la mayoría de servidores multigpu estándar; solo es viable en hardware Apple con memoria unificada muy grande.
- Dependencia de hardware: el formato MLX solo se ejecuta en Apple Silicon; no hay conversión a GGUF, vLLM ni otros runtimes en este repositorio.
- Idiomas limitados: solo inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Contexto modesto para su escala: 16K tokens es reducido frente a modelos contemporáneos con 128K o más, lo que limita tareas de documento largo.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de sesgos; al ser una conversión de un modelo base sin datos de alineación documentados, el riesgo persiste.
- Licencia restrictiva: la Tencent Hy License, Version 1.0, puede imponer condiciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- Fidelidad de cuantización: aunque el 8-bit conserva un 94,118% de coincidencia top-1 en WikiText-2, existe degradación medible frente a BF16 (KL de 0,038634), que puede acumularse en cadenas de razonamiento largas.
- `--trust-remote-code` obligatorio: la ejecución requiere cargar código remoto (`hy_v4.py`), lo que implica un riesgo de seguridad que debe evaluarse en entornos controlados.
- Sin datos de tool calling ni de agentes: no se documenta soporte de function calling, lo que limita su uso en pipelines de agentes.
- Repositorio de terceros: la conversión la mantiene Xylolabs, no Tencent; la calidad y el soporte dependen de ese tercero.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Licencia: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/LICENSE
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico de coincidencia top-1: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/resolve/main/accuracy-top1-dark.png
