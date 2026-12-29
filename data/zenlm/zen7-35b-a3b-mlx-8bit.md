# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 Base 35B-A3B MLX 8-bit es un paquete cuantizado a 8 bits en formato MLX del modelo base zenlm/zen7-35b-a3b, distribuido por la organizacion zenlm (Hanzo AI, Inc. y Zoo Labs Foundation). El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40 capas y enrutado de 8 expertos por token sobre un total de 256 expertos, lo que da lugar a la denominacion 35B-A3B: aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El objetivo declarado del autor es la generacion de texto y la programacion agentica (etiquetas "agentic-coding" y "mcp").

La relevancia de este paquete radica en su orientacion a Apple Silicon: la cuantizacion MLX a 8 bits reduce la huella frente al modelo base en BF16, permitiendo ejecutar un MoE de esta escala en equipos con memoria unificada, algo que no es viable en BF16 en la mayoria de estaciones de trabajo de gama alta. La model card declara una ventana de hasta 1.048.576 posiciones en la configuracion Qwen4 MoE, aunque el propio autor advierte que ese limite de posicion no garantiza la calidad de recuperacion sobre longitudes de contexto tan grandes.

El repositorio se publico el 7 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026. No se acompana de ningun informe de benchmarks y el autor senala que la certificacion de formato emparejado ("paired-format certification") sigue sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4 MoE), 40 capas, 8 expertos enrutados por token de 256 |
| Parametros totales | Aproximadamente 35.000 millones (según la denominación 35B-A3B; recuento no verificado en el paquete cuantizado) |
| Parametros activos | Aproximadamente 3.000 millones (según la denominación A3B; recuento no verificado) |
| Longitud de contexto | Hasta 1.048.576 posiciones según config.json; calidad de recuperación no verificada |
| Tipos de cuantizacion | 8-bit MLX (formato de este paquete); el modelo base puede publicarse en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en 12 shards (59.009.432.378 bytes) con index JSON; pesos auxiliares en safetensors (extras/zen7_loop_weights.safetensors, 24.549.787 bytes) |
| Biblioteca | MLX (library_name: mlx) |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2026-12-28 |
| Version de release | v20261218-v2g-enso-v2-hardortho-a085 |
| Suma de verificacion | SHA256SUMS (59.033.982.165 bytes totales en 13 archivos) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de 40 capas con 256 expertos enrutados y activacion top-8 por token, además del campo de configuracion `ple_layer_ids = [2]` y 1.048.576 posiciones maximas. Se incluyen pesos de recurrencia o bucle (zen7_loop_weights.safetensors, 24,5 MB) y el paquete declara 76 tensores cuantizados actualizados y 16 tensores BF16 actualizados en la release v20261218-v2g-enso-v2-hardortho-a085.

La model card disponible no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o alguna fase de ajuste por preferencias. Tampoco se detalla si hay decodificacion especulativa, atencion lineal o metodos de atencion dispersa. No hay informacion publica en el material proporcionado sobre la innovacion tecnica de los pesos de recurrencia ni sobre el papel de `ple_layer_ids`.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Programacion agentica: el autor etiqueta el paquete como "agentic-coding", indicando soporte previsto para flujos de desarrollo asistido por agente.
- Soporte de MCP (Model Context Protocol) segun etiqueta de la model card; el nivel de implementacion no se especifica.
- Razonamiento y generacion de codigo en el contexto de tareas de ingenieria de software.
- Capacidades multilingues declaradas para ingles, chino y otros idiomas.
- Formato MLX optimizado para ejecucion en Apple Silicon (memoria unificada).

No se documentan en la informacion disponible capacidades de vision, audio, tool calling detallado (esquema de funciones), ni un modo de razonamiento explicito o etiquetas think.

## Casos de uso

- Asistente de programacion en macOS: el modelo se puede cargar con MLX en un Mac Studio o MacBook Pro de gama alta y usarse como copiloto local para autocompletado, explicacion de codigo y generacion de funcionalidades sin enviar datos a la nube, gracias a las etiquetas "agentic-coding" y al formato MLX.
- Flujos de agentes con MCP: al declarar soporte de MCP, el modelo puede conectarse a servidores de herramientas locales (sistemas de archivos, git, terminal) y coordinar tareas de varios pasos; su licencia Apache-2.0 permite integrarlo en productos internos sin restricciones copyleft.
- Analisis de repositorios grandes: la ventana nominal de hasta 1.048.576 posiciones permite pasar codigo de repositorios completos, aunque el autor advierte que la recuperacion real sobre contextos tan largos no esta garantizada, por lo que su uso mas fiable es con contextos de decenas de miles de tokens.
- Generacion de documentacion y traduccion tecnica: al cubrir ingles, chino y multilingue, se puede usar en documentacion multilingue y localizacion de contenido tecnico dentro de equipos con presencia en Asia y Occidente.
- Despliegue en entornos con memoria unificada limitada: la cuantizacion 8-bit MLX reduce el peso a aproximadamente 59 GB de archivos en disco, lo que permite ejecutar un MoE de 35B en equipos Apple de gran capacidad donde BF16 no cabria.
- Procesos batch de generacion de codigo en CI local: puede integrarse en scripts de revision automatica de parches o generacion de tests ejecutando el modelo en MLX sobre un runner macOS con memoria suficiente.
- Prototipado de chatbots multilingues: la combinacion de licencia Apache-2.0, formato safetensors verificable por SHA256 y soporte zh/en lo hace adecuado para prototipos en produccion sin restricciones de redistribucion, siempre que se verifique la integridad de los archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no acompana al paquete ningun informe de benchmarks.

## Requisitos de hardware

- Inferencia en Apple Silicon: la model card esta pensada para Apple Silicon (etiqueta "apple-silicon"). El paquete 8-bit MLX ocupa aproximadamente 59 GB en disco (12 shards de safetensors mas pesos auxiliares), por lo que el equipo debe disponer de suficiente memoria unificada para cargar los pesos, por encima de los 60 GB de RAM recomendables.
- GPU compatibles: MLX requiere Apple Silicon (series M1, M2, M3 o M4, preferiblemente variantes Max, Ultra o Studio). No es un formato para GPU NVIDIA o AMD directamente; para estas se necesitarian formatos GGUF, safetensors BF16 o cuantizaciones con vLLM/llama.cpp/TGI.
- GPU de consumo: en tarjetas graficas de consumo (RTX 4090 de 24 GB, etc.) el paquete MLX no se puede cargar; el modelo base en BF16 o cuantizaciones GGUF serian la via correcta para esos entornos.
- Opciones de despliegue: MLX (libreria nativa usada en este repo), potencialmente converters desde MLX a GGUF para llama.cpp u Ollama; la model card solo enlaza el paquete MLX y no documenta despliegue en vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad ni de memoria pico en la informacion proporcionada.
- Verificacion de archivos: se recomienda descargar en un directorio limpio y validar con `shasum -a 256 -c SHA256SUMS`, como indica la model card.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones completas de modelos comparables. Una comparativa basada en caracteristicas verificables requiere contrastar con otros MoE cuantizados en MLX de tamano similar, pero no se han aportado datos de esos modelos en el material. Por tanto, se indica "no disponible" para los valores comparativos.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zen7-35b-a3b-mlx-8bit | ~35B (A3B) | 1.048.576 nominal | Apache-2.0 | Hugging Face, MLX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables; cualquier evaluacion de rendimiento debe realizarse con un conjunto de pruebas propio.
- Contexto nominal de 1.048.576 posiciones no implica recuperacion efectiva a esa longitud; la propia model card advierte de esto.
- El recuento de parametros (35B totales, ~3B activos) figura en la denominacion y en las etiquetas, pero el alcance del recuento no esta verificado.
- La certificacion de formato emparejado ("paired-format certification") sigue sin verificar segun la model card, lo que deja abierta la comparabilidad frente a otros formatos del mismo base model.
- Sesgos y ruido: no hay informacion sobre sesgos de genero, origen o idioma en el material proporcionado; al cubrir chino e ingles, los sesgos culturales pueden diferir entre idiomas.
- Riesgo de alucinacion: no evaluado por el autor; al ser un modelo de generacion sin benchmarking, el riesgo debe asumirse en produccion.
- Licencia Apache-2.0 permite uso comercial y redistribucion; se debe respetar la atribucion del NOTICE y mantener la mencion a Hanzo AI, Zoo Labs Foundation y Zen LM.
- El paquete esta orientado exclusivamente a MLX/Apple Silicon; en otros entornos es necesario convertir o usar otro formato, con posible perdida de fidelidad de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- SHA256SUMS del paquete: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Nota de atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
