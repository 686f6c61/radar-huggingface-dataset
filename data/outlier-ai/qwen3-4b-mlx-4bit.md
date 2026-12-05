# Outlier-Ai/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-4B, realizada por Outlier-Ai para su ejecucion local en Apple Silicon (chips M1, M2, M3 y M4). No se trata de un modelo entrenado desde cero, sino de un artefacto derivado que preserva los pesos del modelo original de Alibaba Qwen en una representacion de 4 bits optimizada para el framework MLX de Apple, lo que reduce el peso del repositorio a unos 2,3 GB y permite inferencia en memoria unificada de equipos Mac sin GPU dedicada.

El modelo base Qwen3-4B pertenece a la familia Qwen3, con 4.022.468.096 parametros totales, arquitectura transformer densa (no MoE) y soporte para modo de razonamiento con etiquetas think, ademas de tool calling y generacion de texto multilingue en 15 idiomas. La cuantizacion a 4 bits mantiene estas capacidades dentro de un espacio de almacenamiento mucho menor, a costa de una perdida de precision que el autor no cuantifica en la model card.

Su relevancia actual reside en la demanda de LLMs ejecutables en local con privacidad total (sin nube ni claves de API) en hardware de consumo Apple. La licencia Apache 2.0 heredada del modelo original permite uso comercial, lo que facilita su integracion en aplicaciones de escritorio, prototipos y flujos offline. Cabe senalar que la model card indica explicitamente que las cifras mencionadas provienen de experimentos internos y no de pruebas de release del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | 4 bits (MLX 4-bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B original: un transformer denso de 4.022 millones de parametros con atencion por cabezas y las innovaciones propias de la familia Qwen3, incluido el modo de razonamiento explicito mediante etiquetas think y el soporte nativo de tool calling. Esta version no introduce cambios arquitectonicos: Outlier-Ai aplica unicamente cuantizacion de pesos a 4 bits y los empaqueta en el formato MLX para su carga con la libreria mlx-lm.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla el metodo exacto de cuantizacion (por ejemplo, group size, calibracion o si se aplico cuantizacion solo a pesos o tambien a activaciones). La model card se limita a indicar que los campos de licencia y modelo base se heredan del original y que las cifras citadas proceden de experimentos internos, no de pruebas de release.

## Capacidades

- Generacion de texto conversacional y de instruct en 15 idiomas, incluido el castellano.
- Razonamiento explicito mediante modo thinking (etiquetas think) heredado de Qwen3.
- Tool calling y function calling, segun los tags del repositorio.
- Soporte de uso en agentes y razonamiento multi-paso (tag tool-use, reasoning).
- Ejecucion local y offline en Apple Silicon, sin nube ni claves de API.
- Inferencia en memoria unificada mediante Metal y el framework MLX.
- Capacidades multilingues amplias: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno directamente en un MacBook o Mac mini, sin enviar datos a la nube, lo que resulta adecuado para usuarios que priorizan privacidad.
- Prototipado de agentes con tool calling: al soportar function calling, se puede integrar en flujos donde el modelo decide que herramienta invocar (por ejemplo, consultas a APIs locales o scripts del sistema) antes de generar la respuesta final.
- Generacion de codigo y asistencia en el editor: con 4.022 millones de parametros y modo thinking, es viable como autocompletado o explicador de fragmentos de codigo en entornos de desarrollo locales, sin depender de servicios externos.
- Procesamiento de documentos confidenciales: resumen, extraccion y reescritura de textos sensibles (contratos, informes medicos) en equipos personales, evitando la exposicion de datos a terceros.
- Educacion y tutoria offline: explicaciones paso a paso y resolucion de problemas con razonamiento visible, util en entornos sin conectividad o con restricciones de red.
- Internacionalizacion de aplicaciones: al cubrir 15 idiomas, sirve para tareas de traduccion y localizacion ligera en pipelines de desarrollo, con la salvedad de que la calidad por idioma no esta cuantificada en la informacion disponible.
- Automatizacion de tareas de escritorio en Mac: integracion mediante mlx-lm en scripts que clasifican, resumen o transforman texto localmente, con latencia baja gracias a la cuantizacion a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para esta conversion cuantizada, y advierte que las cifras mencionadas en el documento original corresponden a experimentos internos y no a pruebas de release.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 2,3 GB en 4 bits; se recomienda al menos 4-6 GB de memoria unificada libre para cargar el modelo y mantener contexto, aunque la cifra exacta no esta documentada.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon (M1, M2, M3, M4) con memoria unificada.
- Cabe en consumer hardware: si, en MacBook Air, MacBook Pro, Mac mini y Mac Studio con chips M1 o posteriores.
- Opciones de despliegue: mlx-lm (libreria oficial), la app Outlier para macOS y cualquier runtime compatible con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen3-4B-MLX-4bit | 4.022 M | no disponible | 4 bits | apache-2.0 | Apple Silicon (MLX) |
| Outlier-Ai/Qwen3-8B-MLX-4bit | no disponible | no disponible | 4 bits | apache-2.0 (heredada) | Apple Silicon (MLX) |
| Outlier-Ai/Qwen3-14B-MLX-4bit | no disponible | no disponible | 4 bits | apache-2.0 (heredada) | Apple Silicon (MLX) |
| Qwen/Qwen3-4B (original) | 4.022 M | no disponible | sin cuantizar | apache-2.0 | Multiplataforma |

La comparativa se limita a conversiones del mismo autor y al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo Qwen3-4B original; el autor no documenta la magnitud de esa perdida.
- Riesgo de alucinacion inherente a los LLM de este tamano, especialmente en tareas de conocimiento factual y razonamiento largo.
- La model card advierte que las cifras citadas provienen de experimentos internos y no de pruebas de release, por lo que no deben tomarse como garantia de rendimiento.
- Solo funciona en plataformas con MLX (Apple Silicon); no es portable a CUDA, ROCm ni CPU generica sin reconversion.
- La longitud de contexto efectiva no se especifica en la informacion disponible; conviene verificar el modelo base antes de usarlo en tareas de contexto largo.
- La calidad multilingue por idioma no esta cuantificada; el soporte declarado de 15 idiomas no implica rendimiento homogeneo.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar la model card original de Qwen3-4B para condiciones adicionales.
- El modelo se distribuye como conversion de un tercero (Outlier-Ai), no como lanzamiento oficial de Alibaba Qwen; la responsabilidad de validacion en produccion recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- App Outlier: https://outlier.host/
- Conversion Qwen3-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Conversion Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversion Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
