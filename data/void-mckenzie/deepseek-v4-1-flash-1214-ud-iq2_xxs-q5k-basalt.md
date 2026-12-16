# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt es un paquete de pesos cuantizados en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214, desarrollado originalmente por DeepSeek y convertido por el usuario void-mckenzie para su uso con el motor de inferencia local Basalt (orientado a GPU NVIDIA Blackwell, sm_120). No es un modelo entrenado desde cero, sino una conversión y reempaquetado de la cuantización UD-IQ2_XXS publicada por Unsloth, con la tabla Engram sustituida por una versión Q5_K.

El paquete combina expertos enrutados cuantizados a IQ2_XXS, una tabla Engram de 125,9 GiB en Q5_K, proyecciones densas en Q6_K/Q8_0 y BF16, un proyector de visión `mmproj-BF16.gguf` y un borrador DSpark en Q8_0 para decodificación especulativa. El repositorio ocupa 310 GB y está pensado para despliegue local en configuraciones multi-GPU, no para ejecución en hardware de consumo.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala con ventana de contexto nativa de hasta 1.048.576 tokens y capacidades de visión y decodificación especulativa sobre un motor especializado, aunque el ecosistema de ejecución (Basalt) es muy nicho y el modelo base no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); 40 capas, 384 expertos por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Nativa 1.024–1.048.576 tokens; configuración sugerida `--max-context 614400` con 2 slots |
| Tipos de cuantizacion | Expertos IQ2_XXS; tabla Engram Q5_K (tipo GGML 13); proyecciones densas Q6_K/Q8_0; embedding de tokens Q8_0; normas, hyper-connection, sinks y sesgos de router en F32; compresor e indexer en BF16; proyector de visión BF16; drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | `.basalt` (14 secciones, 923 tensores de layout); fuente GGUF de Unsloth |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 40 capas y 384 expertos por capa, según los metadatos del paquete Basalt. La tabla Engram (`per_layer_token_embd.weight`) contiene 768.022.850 filas en Q5_K, con un error RMSE relativo frente a BF16 de 0,0356 (mediana sobre 3.000 filas aleatorias según el README de Unsloth). El paquete incluye pesos de hyper-connection, sinks de atención, sesgos de router, tensores de compresor e indexer, lo que sugiere mecanismos de atención comprimida o indexada, aunque no se detalla su funcionamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paquete incorpora un borrador DSpark en Q8_0 para decodificación especulativa, activado por defecto, y un proyector de visión BF16 que habilita entrada de imágenes en las superficies API de OpenAI y Anthropic. La cuantización KV por defecto es FP8 (filas de ventana FP8, filas comprimidas FP4 e index keys cuantizadas, 920 B por posición), frente a 3.200 B por posición en FP16.

## Capacidades

- Generación de texto y razonamiento de propósito general (capacidades específicas del modelo base no documentadas).
- Procesamiento de imágenes mediante el proyector de visión `mmproj-BF16.gguf`, habilitable con `--vision dynamic`.
- Decodificación especulativa con el drafter DSpark Q8_0 incluido.
- Contexto largo nativo de hasta 1.048.576 tokens, con configuración práctica de 614.400 tokens y 2 slots.
- Compatibilidad con superficies API de OpenAI y Anthropic a través de Basalt.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo admite hasta 614.400 tokens de contexto configurados, lo que permite procesar libros completos, expedientes o repositorios de código en una sola pasada sin fragmentación.
- Procesamiento de documentos con imágenes: con `--vision dynamic` se pueden enviar capturas, diagramas o páginas escaneadas junto a texto para extracción y resumen combinados.
- Investigación sobre cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de IQ2_XXS en expertos y Q5_K en la tabla Engram sobre la calidad de salida.
- Despliegue local en clústeres con Blackwell: equipos con varias GPU sm_120 pueden servir el modelo con Basalt usando `--gpu-mode peer` y KV en FP8.
- Evaluación de decodificación especulativa: el drafter DSpark integrado permite medir ganancias de throughput frente a decodificación estándar en el mismo motor.
- Experimentación con contextos ultra-largos: la ventana de 1.048.576 tokens nativa permite probar tareas de recuperación en contexto y razonamiento de largo alcance.
- Integración en pipelines con API compatible OpenAI/Anthropic: Basalt expone ambas superficies, lo que facilita conectar el modelo a clientes existentes sin adaptadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 288,8 GiB en disco (310.047.528.478 bytes); la tabla Engram de 125,9 GiB se transmite desde disco por defecto, por lo que la VRAM necesaria depende de cuántas secciones se mantengan residentes. No se proporciona una cifra cerrada de VRAM.
- GPU recomendadas: NVIDIA Blackwell (sm_120) según el README; el comando de ejemplo usa `--gpu 0,1 --gpu-mode peer`, es decir, al menos dos GPU.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamaño del paquete y la arquitectura objetivo.
- Opciones de despliegue: Basalt (`basalt serve`); el modelo base está disponible también en GGUF de Unsloth, lo que abre la puerta a otros motores GGUF, aunque este paquete concreto es específico de Basalt.
- Latencia y throughput: no disponibles. El borrador DSpark está pensado para acelerar la decodificación, pero no se publican cifras.
- Configuración de referencia: `--kv fp8 --max-context 614400 --max-running 2 --vision dynamic`; no admite `--resident-experts` ni `--kv int8` (reservados a qwen4exp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt | no disponible (MoE, 40 capas, 384 expertos) | 1.024–1.048.576 | `.basalt` | MIT | Este paquete; motor Basalt, sm_120 |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | no disponible | 1.024–1.048.576 | `.basalt` | MIT | Variante con tabla Engram MXFP8E; resto byte-idéntico |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt | no disponible | 1.024–1.048.576 | `.basalt` | MIT | Variante con tabla Engram IQ4NL |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | GGUF | MIT (heredada) | Fuente de la cuantización UD-IQ2_XXS y del proyector de visión |

## Limitaciones y advertencias

- La cuantización IQ2_XXS de los expertos es extremadamente agresiva; cabe esperar degradación de calidad frente a BF16, aunque no se publican métricas de evaluación.
- La tabla Engram en Q5_K tiene un RMSE relativo de 0,0356 frente a BF16 según Unsloth; es una aproximación, no una copia exacta.
- El paquete solo es ejecutable con Basalt; no es un GGUF estándar y no funciona directamente en llama.cpp, Ollama, vLLM o TGI.
- Requiere GPU NVIDIA Blackwell (sm_120) y, según el ejemplo, al menos dos GPU en modo peer; el despliegue en otras arquitecturas no está soportado según el README.
- La tabla Engram se transmite desde disco por defecto, lo que puede introducir latencia dependiente del almacenamiento.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinación del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones del modelo original antes de uso comercial.
- No se dispone de información sobre tool calling, agentes o modo de razonamiento; no deben asumirse en producción sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquete base MXFP8E: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Variante IQ4NL: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt
- Variante MXFP8E 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Variante Q6KE 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
