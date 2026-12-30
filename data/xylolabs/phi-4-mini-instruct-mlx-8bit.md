# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen
Phi-4-mini-instruct-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs el 3 de diciembre de 2026. Su objetivo es ofrecer el modelo base de Microsoft en un formato ejecutable nativamente sobre Apple Silicon mediante la librería mlx-lm, reduciendo el peso de los pesos a unos 4,08 GB con una pérdida de precisión medida y publicada.

El modelo resuelve un problema práctico: desplegar un transformer compacto de la familia Phi-4-mini en portátiles y equipos de escritorio Mac con memoria unificada de 16 GB o más, manteniendo una ventana de contexto de 32K tokens. Frente a la versión de referencia en BF16, la cuantización 8-bit con agrupación affine de tamaño 64 (g=64) y normas, escalas y sesgos en BF16 conserva una divergencia KL media de 0,07758 y una coincidencia top-1 del 86,05% sobre WikiText-2.

Es relevante para desarrolladores que quieren inferencia local en Mac sin recurrir a runtimes CUDA. La licencia MIT del modelo base se mantiene, y el repositorio incluye tanto el quickstart con mlx_lm como una tabla de compatibilidad por memoria unificada, lo que facilita la elección del hardware antes de descargar el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi-3 (clase Phi-4-mini), transformer denso; empaquetado en formato MLX |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (32K segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, con custom_code) |
| Libreria | mlx-lm |
| Tamano del repositorio | 4,1 GB |
| Tarea | Text-generation, conversational |
| Modelo base | microsoft/Phi-4-mini-instruct (commit cfbefacb) |
| Revisiones asociadas | Xylolabs/Phi-4-mini-instruct-MLX-4bit |

## Arquitectura y entrenamiento
La cuantizacion se aplica sobre microsoft/Phi-4-mini-instruct, un transformer denso de la familia Phi-3/Phi-4-mini. El procedimiento de Xylolabs usa cuantizacion affine de 8 bits con grupos de 64 parámetros (g=64) y mantiene las capas de normalización, escalas y sesgos en BF16 para minimizar la degradación numérica. Los pesos se almacenan en safetensors y requieren el flag custom_code del cargador de mlx-lm, ya que la configuración del modelo puede no ser reconocida por versiones antiguas de la librería.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base se entrenó con RLHF, DPO u otras etapas de alineamiento. La única métrica publicada de fidelidad frente a la referencia BF16 corresponde a la cuantización: 0,07758 de divergencia KL media y 86,05% de coincidencia top-1 sobre WikiText-2, y 0,11291 de KL y 83,14% top-1 sobre prosa reservada. Existe también una variante de 4 bits con cuantización OBS que pierde algo más de precisión (KL 0,10626 sobre WikiText-2) a cambio de 2,55 GB de tamaño.

## Capacidades
- Generacion de texto en ingles y otros idiomas: no hay lista de idiomas publicada en la ficha, por lo que se debe asumir el soporte multilingue del modelo base (no documentado aqui).
- Conversacion multi-turno: la pipeline es text-generation con etiqueta conversational.
- Ventana de contexto de 32K tokens: adecuada para documentos largos y conversaciones extensas.
- Formato nativo para Apple Silicon, ejecutable via mlx-lm.
- Compatible con flujos de agentes de codigo, segun la propia model card, que sugiere un prompt para lanzar el modelo desde un agente.
- Variante cuantizada a 4 bits disponible para reducir memoria a coste de ligera perdida de precisión.
- No se han documentado capacidades de vision, audio, tool calling explicito, ni modo de razonamiento en la informacion proporcionada.

## Casos de uso
- Inferencia local en MacBook Air con 16 GB de memoria unificada: segun la tabla del autor, el modelo encaja en 16 GB con contexto completo de 32K, ideal para asistentes personales sin conexión.
- Asistentes de codigo en escritorio Apple Silicon: el quickstart con `mlx_lm.generate` permite integrarlo en editores o agentes locales que ejecutan mlx-lm, evitando servicios en la nube.
- Procesamiento de documentos largos en local: los 32K de contexto permiten resumir o extraer información de contratos, artículos o informes sin dividirlos en fragmentos.
- Prototipado rapido de chatbots: la pipeline conversational y la licencia MIT facilitan iterar sobre prototipos sin restricciones de uso comercial.
- Analisis de texto en entornos con privacidad estricta: al ejecutarse en MLX sobre memoria unificada local, los datos no salen del dispositivo, lo cual es util en sectores regulados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a la referencia BF16, lo que permite integrar el 8-bit frente al 4-bit en pipelines de benchmarking propio.
- Despliegue en Mac Studio o Mac mini con 24-64 GB: la tabla de hardware del autor recomienda estos equipos para mayor paralelismo, y pueden alojar varias instancias simultaneas del mismo modelo.

## Benchmarks y rendimiento
La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo cuantizado, aunque sí incluye una tabla de fidelidad frente a BF16.

| Metrica | MLX 8-bit (g=64) | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano en disco | 4,08 GB | 2,55 GB |
| WikiText-2 KL media | 0,07758 | 0,10626 |
| WikiText-2 top-1 | 86,05% | 83,59% |
| Prosa reservada KL media | 0,11291 | 0,13925 |
| Prosa reservada top-1 | 83,14% | 81,32% |

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- Memoria unificada minima: 16 GB (MacBook Air o Mac mini), segun la tabla del autor, con contexto completo de 32K.
- Equipos validados por el autor: MacBook Air/mini 16 GB, MacBook Pro/mini 24 GB, MacBook Pro 36 GB, MacBook Pro/mini 48 GB, MacBook Pro/Studio 64 GB, Mac Studio 128 GB y Mac Studio Ultra 256 GB. En todos los casos indica contexto 32K.
- Tarjetas graficas CUDA (A100, H100, RTX 4090, etc.): no aplica, el formato MLX esta orientado a Apple Silicon; el autor no documenta compatibilidad con CUDA.
- Opciones de despliegue: mlx-lm (libreria oficial del repo), generacion via `mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-8bit --prompt "..."`. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Plataforma | Fidelidad frente a BF16 |
|---|---|---:|---:|---|---|---|
| Xylolabs Phi-4-mini-instruct-MLX-8bit | 8-bit affine g=64 | 4,1 GB | 32K | MIT | Apple Silicon (MLX) | KL 0,07758 (WikiText-2) |
| Xylolabs Phi-4-mini-instruct-MLX-4bit | 4-bit OBS | 2,55 GB | 32K | MIT | Apple Silicon (MLX) | KL 0,10626 (WikiText-2) |
| microsoft/Phi-4-mini-instruct | BF16 | No disponible | 32K | MIT | CUDA / CPU / MLX | Referencia |
| Otras cuantizaciones GGUF/MLX de Phi-4-mini | Variable | Variable | 32K | MIT | Multiple | No comparado en la model card |

La ficha del autor compara explicitamente con su propia variante de 4 bits; frente a otros formatos de cuantizacion (GGUF, AWQ, GPTQ) de Phi-4-mini no se han publicado cifras.

## Limitaciones y advertencias
- Al ser una cuantizacion, introduce degradacion frente al BF16 de referencia: KL media 0,07758 y top-1 86,05% en WikiText-2; las tareas sensibles a un bit de precisión pueden degradarse más.
- La model card no enumera idiomas soportados; asumir el soporte multilingue del modelo base sin verificacion adicional puede ser arriesgado.
- La cuantizacion affine 8-bit no esta exenta de sesgos heredados de microsoft/Phi-4-mini-instruct; la ficha no documenta una evaluacion especifica de sesgos.
- No hay resultados publicados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta version cuantizada; la evaluacion se limita a metricas de fidelidad.
- Requiere cargador `custom_code` y una version reciente de mlx-lm; la model card avisa de que el modelo puede no cargar en versiones antiguas.
- Licencia MIT: sin restricciones para uso comercial, pero conservar atribuciones al modelo base y a la cuantizacion.
- No aplica a hardware CUDA ni a despliegues en servidores Linux con NVIDIA sin conversion previa del formato.
- No se han documentado capacidades de tool calling, agentes formales ni modo de razonamiento; la model card sugiere probar el modelo desde agentes de codigo, pero no hay pruebas publicadas de rendimiento en ese escenario.
- El recuento de parámetros del modelo base no se publica en la informacion disponible; la estimacion de VRAM debe hacerse a partir del tamaño de los pesos cuantizados (4,1 GB), no del numero de parámetros.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-8bit/
- mlx-lm (libreria): https://github.com/ml-explore/mlx-lm
- Repositorio del autor para el pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
