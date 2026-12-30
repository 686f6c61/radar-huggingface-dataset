# Xylolabs/Ling-3.0-flash-Sante-MLX-3bit

## Resumen

Ling-3.0-flash-Sante-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo MoE especializado en salud y razonamiento medico desarrollado por inclusionAI (Ant Group). El modelo original combina 124.000 millones de parametros totales con 5.100 millones activos por token, y esta cuantizacion de Xylolabs reduce el peso a 56,74 GB (52,85 GiB) para su ejecucion en Apple Silicon con 96 GB de memoria unificada.

La relevancia de esta build radica en que permite ejecutar localmente en un Mac un modelo de 124B especializado en dominios clinicos, con contexto de hasta 256K tokens y modo de razonamiento nativo (etiquetas think), a costa de una perdida de fidelidad medida frente al checkpoint BF16 original. Es una variante orientada a entornos con memoria limitada, no una version de maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida lineal (bailing_hybrid): Kimi Delta Attention (KDA), MLA con gate y capas MoE dispersas |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,1B por token |
| Longitud de contexto | 256K tokens (entrenamiento) |
| Tipos de cuantizacion | 3 bits MLX, group_size=64; tronco en Q8 con MLA absorbida (embed_q/unembed_out); normas y routers en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante es una MoE hibrida que combina atencion lineal Kimi Delta Attention (KDA), atencion MLA con gate y capas MoE dispersas, activando solo 5,1B de sus 124B parametros por token. El entrenamiento se extiende hasta 256K tokens de contexto, orientado a analisis de documentos largos, sintesis de evidencia e investigacion multi-paso. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion del dataset.

Esta build concreta aplica cuantizacion de 3 bits (group_size=64) a los expertos enrutados de las capas 2 a 41, mantiene el tronco en Q8 con MLA absorbida y conserva normas y routers en BF16/F32. El drafter MTP no se incluye porque mlx-lm no lo carga, por lo que no hay decodificacion especulativa disponible en esta variante.

## Capacidades

- Razonamiento medico y conocimiento clinico especializado (tareas profesionales de salud, razonamiento complejo, seguridad sanitaria).
- Modo de razonamiento activado por defecto mediante etiquetas think.
- Tool calling / function calling mediante frameworks de servicio compatibles.
- Flujos asistidos por herramientas y colaboracion multi-agente.
- Deep research y sintesis de evidencia sobre documentos largos (hasta 256K tokens).
- Generacion de texto conversacional y respuesta a preguntas.
- Capacidades generales heredadas de Ling-3.0-flash.
- Capacidades multilingues: no disponible.

## Casos de uso

- Sintesis de evidencia clinica: el modelo procesa articulos y guias extensas dentro de su ventana de 256K tokens y genera resumenes estructurados con razonamiento explicito, adecuado para revisiones de literatura asistidas por humanos.
- Investigacion medica multi-paso: encadenamiento de consultas con tool calling para recuperar y contrastar fuentes antes de emitir una conclusion, con trazabilidad del razonamiento.
- Asistencia a la documentacion clinica: generacion y normalizacion de notas o resumenes a partir de texto estructurado, siempre con revision humana cualificada.
- Ejecucion local en Mac de 96 GB: despliegue sin GPU dedicada ni nube, util para prototipado e investigacion con datos sensibles que no deben salir del equipo.
- Agentes de deep research: orquestacion multi-agente donde el modelo actua como razonador central que delega busquedas y verifica resultados.
- Evaluacion comparativa de cuantizaciones: uso de esta build como referencia de baja memoria frente a las variantes MLX-4bit, 6bit, 8bit, NVFP4 y GGUF del mismo modelo base.
- Formacion y prototipado en salud digital: entorno de pruebas para pipelines de razonamiento medico antes de pasar a una build de mayor precision.

## Benchmarks y rendimiento

Datos de fidelidad frente al checkpoint BF16 original, medidos en NVIDIA H200:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-3bit | 56,74 GB | 0,0273 | 93,30% | 0,1001 | 92,02% | 0,0240 | 92,77% | 0,0505 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 56,74 GB (52,85 GiB); caben en un Mac con 96 GB de memoria unificada.
- Variantes hermanas: MLX-4bit para 96-128 GB, MLX-6bit para 128-192 GB y MLX-8bit para 192 GB.
- GPU dedicadas: no aplica para MLX; la medicion de fidelidad se realizo en H200 pero la inferencia de esta build es para Apple Silicon.
- Cabe en GPU de consumo: no disponible para esta build MLX; las variantes GGUF y NVFP4 son las indicadas para otros entornos.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Ling-3.0-flash-Sante-MLX-3bit`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-MLX-3bit | 124B (5,1B activos) | 256K | MLX 3 bits | MIT | Mean KL 0,0505 frente a BF16 |
| Ling-3.0-flash-Sante-MLX-4bit | 124B (5,1B activos) | 256K | MLX 4 bits | MIT | 96-128 GB de memoria |
| Ling-3.0-flash-Sante-MLX-6bit | 124B (5,1B activos) | 256K | MLX 6 bits | MIT | 128-192 GB de memoria |
| Ling-3.0-flash-Sante-MLX-8bit | 124B (5,1B activos) | 256K | MLX 8 bits | MIT | 192 GB de memoria |
| Ling-3.0-flash-Sante (BF16) | 124B (5,1B activos) | 256K | safetensors | MIT | Checkpoint de referencia |

## Limitaciones y advertencias

- Es un modelo de investigacion, no un dispositivo medico: sus salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnostico o tratamiento profesional.
- Usos de alto riesgo exigen revision humana cualificada, verificacion independiente y cumplimiento de normativa de privacidad, seguridad y salud.
- La cuantizacion a 3 bits introduce degradacion medible (Mean KL 0,0505; Chat KL 0,1001): es una build para entornos con memoria limitada, no para maxima precision.
- No incluye el drafter MTP, por lo que no hay decodificacion especulativa en mlx-lm.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a modelos de lenguaje; especialmente critico en dominio clinico.
- Licencia MIT en el modelo base y en la cuantizacion; verificar LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Revision del base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash: https://huggingface.co/inclusionAI/Ling-3.0-flash
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Variante NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
