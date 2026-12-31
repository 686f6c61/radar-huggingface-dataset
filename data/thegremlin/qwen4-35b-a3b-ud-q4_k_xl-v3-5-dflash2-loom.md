# thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-dflash2-loom

## Resumen de la ficha

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado en formato GGUF por Unsloth. La ficha que nos ocupa, `thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-dflash2-loom`, no es un modelo entrenado sino un paquete de despliegue para el runtime **Loom** (ROCm/hrx) generado a partir del GGUF sin modificar, orientado específicamente a hardware AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada.

El paquete incluye programas `.loom` compilados, una tarjeta `model.json` y un preset de servicio que expone una API compatible con OpenAI (`/v1/chat/completions`), soporte de *tool calling*, modo de razonamiento configurable (`reasoning_effort` con valores low, high y xhigh), decodificación especulativa mediante Multi-Token Prediction (MTP) con profundidad 7 y entrada de imágenes vía proyector `mmproj-BF16.gguf`. La cuantización empleada es `UD-Q4_K_XL`, una cuantización dinámica de la familia Unsloth Dynamic.

Su relevancia radica en que demuestra que un MoE de 35B puede servirse en un solo SoC con memoria unificada (Strix Halo) a una ventana de contexto de 1.048.576 tokens por petición, algo que en GPUs dedicadas exigiría decenas de gigabytes de VRAM. La ficha, publicada el 30 de diciembre de 2026, registra 0 descargas y 0 likes, y el tamaño del repositorio es de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto; runtime Loom con MTP especulativo |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | 1.048.576 tokens por petición; salida máxima 65.536 tokens (preset `max_tokens`) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic Q4_K_XL); proyector multimodal en BF16 |
| Idiomas soportados | no disponible (no especificados en la ficha) |
| Licencia | MIT |
| Formato de pesos | GGUF (`.loom` + `model.json` como artefactos de despliegue Loom) |

Otros datos de la ficha: concurrencia de 4 peticiones simultáneas con 64 pendientes; `reasoning_effort` con valores `low`, `high`, `xhigh` (por defecto `high`); razonamiento activado por defecto (desactivable con `chat_template_kwargs: {"enable_thinking": false}`); decodificación especulativa MTP con profundidad 7 activada por defecto.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce de forma sustancial el coste computacional por token frente a un modelo denso de tamaño equivalente. El paquete no modifica los pesos: sirve el checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF` (`UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`) tal cual, compilando kernels y un plan de ejecución específicos para el runtime Loom sobre ROCm/amdgpu.

La innovación técnica de esta ficha no reside en el entrenamiento sino en el stack de inferencia: decodificación especulativa por Multi-Token Prediction con profundidad 7 y un borrador derivado del mismo checkpoint (`unsloth/Qwen4-35B-A3B-GGUF`), más soporte de entrada de imágenes a través de un proyector `mmproj-BF16.gguf`. El paquete se generó mediante el flujo de trabajo `loom-skills` sobre un Ryzen AI Max+ 395 "Strix Halo". No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre uso de RLHF, DPO u otras técnicas de alineación del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo *thinking* activado por defecto; se controla con `enable_thinking` y con `reasoning_effort` (`low`, `high`, `xhigh`).
- Entrada multimodal imagen-texto: acepta partes `image_url` al estilo OpenAI y procesa la imagen con el proyector `mmproj-BF16.gguf`.
- Soporte de *tool calling* con formato OpenAI (`tools` y `tool_calls`), lo que habilita pipelines de agentes y razonamiento multi-paso.
- Decodificación especulativa MTP con profundidad 7 activada por defecto, pensada para mejorar la latencia de decodificación.
- Atención de contexto muy largo: 1.048.576 tokens por petición.
- Servicio concurrente: 4 peticiones en paralelo y 64 en cola.
- Salida de hasta 65.536 tokens por petición según el preset.
- Audio: no aplicable según la ficha (ni entrada ni salida).
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de código en local sobre estación de trabajo AMD**: aprovechando el *tool calling* y el modo de razonamiento con `reasoning_effort: high`, el modelo puede resolver tareas de refactorización o depuración dentro de un bucle de agente, sin salir del equipo y sin depender de infraestructura de nube.
- **Análisis de documentos extensos (RAG con contexto masivo)**: la ventana de 1.048.576 tokens por petición permite cargar repositorios completos, informes o transcripciones de varias horas sin fragmentación agresiva, reduciendo la pérdida de información entre trozos.
- **Procesamiento de capturas y diagramas con preguntas en lenguaje natural**: la entrada de imagen (`image_url` más proyector BF16) sirve para extraer texto de capturas de interfaz, describir diagramas de arquitectura o revisar diseños junto a una pregunta textual.
- **Backend compatible con OpenAI para herramientas existentes**: el endpoint `/v1/chat/completions` y el formato habitual de `tools`/`tool_calls` permiten conectar clientes ya escritos para la API de OpenAI cambiando únicamente la URL base y el nombre del modelo.
- **Agentes multi-paso con planificación explícita**: la combinación de *thinking* activable, esfuerzo de razonamiento configurable y MTP para reducir latencia hace viable iterar sobre planes con varias llamadas consecutivas a herramientas en un mismo flujo.
- **Servicio de chat multi-usuario de baja concurrencia**: con 4 peticiones concurrentes y 64 pendientes, es adecuado para un equipo pequeño o un entorno de desarrollo donde cada usuario mantiene conversaciones largas consumiendo gran parte de la ventana de contexto.
- **Evaluación y desarrollo de stack Loom/ROCm**: el paquete, con presets reproducibles (`completion_spin_ns`, `--pool_backing=fixed`) y un GGUF de referencia, sirve como banco de pruebas para medir decodificación especulativa MTP y comparar el runtime con llama.cpp ROCm.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La ficha incluye una tabla de rendimiento frente a llama.cpp ROCm, pero todas las filas están sin medir (marcadas como `—` o n/a) en la versión consultada.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | no medido | no medido | no medido |
| Decode tok/s, contexto 2k | no medido | no medido | no medido |
| Decode tok/s, contexto 32k | no medido | no medido | no medido |
| Prefill tok/s, documento 1k | no medido | no medido | no medido |
| Prefill tok/s, documento 2k | no medido | no medido | no medido |
| Prefill tok/s, documento 8k | no medido | no medido | no medido |
| Prefill tok/s, documento 16k | no medido | no medido | no medido |
| Prefill tok/s, documento 32k | no medido | no medido | no medido |
| 4 streams, decode agregado tok/s | no medido | no medido | no medido |
| Drafted tokens aceptados (MTP) | no medido | n/a | n/a |

Tampoco hay evidencias registradas en las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`): todas figuran como "no evidence".

## Requisitos de hardware

- **Hardware de referencia**: AMD Ryzen AI Max+ 395 "Strix Halo", con memoria unificada y ejecución sobre `amdgpu://` vía ROCm. El paquete está compilado específicamente para esta plataforma.
- **Memoria necesaria**: no se indica una cifra exacta en la ficha. Con cuantización `UD-Q4_K_XL` sobre un MoE de 35B, el peso de los parámetros ronda el rango de decenas de gigabytes; el proyector de visión añade un fichero `mmproj-BF16.gguf` adicional. No hay medición publicada de pico de memoria en esta información.
- **Ajuste temporal**: el preset establece un pool de memoria fijo con `--pool_backing=fixed`, que compromete la memoria por adelantado en lugar de crecer de forma elástica. La ficha también activa espera activa de completions (`completion_spin_ns=4294967295`), lo que consume CPU mientras la GPU trabaja.
- **GPU dedicadas con VRAM**: no se aportan datos de compatibilidad con A100, H100 ni RTX 4090. El paquete apunta a memoria unificada AMD; el GGUF subyacente sí podría servirse en otros motores, pero esa vía no está documentada en esta ficha.
- **Opciones de despliegue**:
  - Loom: `pipx install "hrx-loom[hf]==0.3.0"`, luego `loom-fetch` y `loom-serve`.
  - Lemonade: `lemonade pull thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-dflash2-loom`.
  - llama.cpp: aparece únicamente como referencia de comparación, no como ruta de despliegue del paquete `.loom`.
- **Latencia y throughput**: no disponibles. La tabla de rendimiento del autor no contiene mediciones cumplimentadas, y el roofline no está calculado.

## Comparativa con modelos similares

No hay datos de rendimiento en la ficha, por lo que la comparativa se limita a características declaradas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / formato | Notas |
|---|---|---|---|---|---|
| thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-dflash2-loom | 35B totales / 3B activos (MoE) | 1.048.576 por petición | MIT | Paquete Loom para Strix Halo; 0 descargas | Incluye MTP, tool calling, visión y API OpenAI |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible en esta ficha | no disponible | GGUF (cuantizaciones dinámicas UD) | Modelo base y borrador especulativo del paquete |
| llama.cpp (ROCm) sirviendo el mismo GGUF | 35B totales / 3B activos (MoE) | no disponible | n/a (motor) | Engine de inferencia | Referencia de comparación; márgenes sin medir |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Estado de validación**: todas las puertas de corrección de la ficha aparecen sin evidencia (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`). No hay verificación publicada de que las salidas coincidan con la referencia de llama.cpp.
- **Rendimiento sin medir**: la tabla comparativa frente a llama.cpp no contiene cifras, por lo que no puede afirmarse ventaja alguna de velocidad del runtime Loom.
- **Muy poca adopción**: 0 descargas y 0 likes, repositorio de 0,0 GB en la fecha de consulta, creado y actualizado el mismo día (30 de diciembre de 2026). Es un artefacto recién publicado y sin escrutinio de la comunidad.
- **Dependencia de plataforma**: los artefactos `.loom` están generados específicamente para AMD Strix Halo y ROCm (`amdgpu://`). No es portable a CUDA ni a CPU sin cambiar de motor y de artefacto.
- **Preset orientado a máximo rendimiento**: `completion_spin_ns=4294967295` implica espera activa y consumo continuo de CPU, y `--pool_backing=fixed` reserva la memoria del pool por adelantado; ambos parámetros pueden resultar inadecuados en entornos multiusuario o con memoria limitada.
- **Discrepancias de decodificación**: la ficha advierte de que Loom puede elegir una palabra distinta en llamadas muy ajustadas respecto a llama.cpp, aunque nunca dentro de una llamada a herramienta.
- **Idiomas y sesgos**: no se declara lista de idiomas soportados ni evaluación de sesgos. No hay datos de alucinación medidos en esta información.
- **Licencia**: MIT, heredada del modelo base según la ficha; permite uso comercial siempre que se conserve el aviso de copyright, pero conviene verificar los términos de los componentes del base y del proyector de visión.
- **Salida máxima limitada por preset**: 65.536 tokens; peticiones que requieran más deben ajustar el preset.
- **Audio y muestreo**: el audio no es aplicable y el método de muestreo aparece como "not determined".

## Enlaces

- Hugging Face (ficha del paquete): https://huggingface.co/thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-dflash2-loom
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Fichero de métricas `info.json` del paquete: referenciado en la model card junto al repositorio (ruta relativa `info.json`).
