# VannethYann/htdemucs-onnx

## Resumen

htdemucs-onnx es una conversión al formato ONNX del modelo Hybrid Transformer Demucs (htdemucs), desarrollado originalmente por Simon Rouard, Francisco Massa y Alexandre Défossez en Meta AI. El modelo resuelve el problema de la separación de fuentes musicales: dado un tema de audio, lo descompone en cuatro pistas independientes (batería, bajo, voz y otros). El autor de esta conversión, VannethYann, no ha modificado los pesos originales, solo el formato de exportación.

La relevancia de esta ficha radica en que permite ejecutar un modelo de separación de fuentes de referencia (publicado en ICASSP 2023) fuera del ecosistema PyTorch, mediante ONNX Runtime, lo que facilita su integración en aplicaciones de escritorio, móviles o pipelines en producción sin dependencia de PyTorch. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

La arquitectura subyacente es un híbrido de transformer y redes convolucionales (demucs), con una transformada de corto tiempo de Fourier (STFT) extraída del grafo ONNX: la aplicación consumidora debe calcular la STFT de entrada y la inversa de salida. El modelo está pensado para audio musical, no para texto, por lo que no dispone de ventana de contexto lingüística ni de capacidades de generación de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (convolucional + transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; segmento de audio definido en htdemucs.json) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (procesa audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (con fichero de configuración htdemucs.json) |

## Arquitectura y entrenamiento

Hybrid Transformer Demucs combina un codificador/decodificador convolucional con capas de atención tipo transformer que operan sobre representaciones temporales y espectrales del audio. La conversión a ONNX elimina del grafo la STFT previa a la red y su inversa posterior; el llamador debe calcularlas como lo hacen `HTDemucs._spec` y `_ispec`. El fichero `htdemucs.json` recoge los ajustes del modelo: frecuencia de muestreo, fuentes de salida y longitud de segmento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable es el uso de transformers híbridos para separación de fuentes musicales, que combina la resolución temporal de las convoluciones con la capacidad de modelado global de la atención.

## Capacidades

- Separación de audio musical en cuatro pistas: batería, bajo, voz y otros.
- Procesamiento por segmentos de audio cuya longitud se define en `htdemucs.json`.
- Ejecución mediante ONNX Runtime, sin dependencia de PyTorch en tiempo de inferencia.
- Integración en aplicaciones de escritorio y móviles (el autor lo usa en la app Khmer Dubber para separar voces de música).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Separación de voces para doblaje: la app Khmer Dubber usa este modelo para aislar la voz de la música y facilitar el doblaje a otro idioma; el modelo es adecuado porque entrega una pista vocal limpia y una pista instrumental separada.
- Karaoke automático: generar pistas instrumentales sin voz a partir de canciones originales, usando la salida "otros" más batería y bajo como base.
- Remezcla y producción musical: extraer stems individuales para remezclas, sampling o edición no destructiva en estaciones de trabajo de audio digital.
- Limpieza de audio para transcripción: aislar la voz antes de pasarla a un sistema de reconocimiento de habla, mejorando la relación señal-ruido en grabaciones musicales.
- Archivado y restauración: separar componentes de grabaciones antiguas para su restauración o análisis musicológico.
- Pipelines de análisis musical: alimentar sistemas de detección de tempo, tonalidad o estructura a partir de stems separados, donde cada pista aporta información más limpia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 0,2 GB, lo que sugiere un modelo de tamaño moderado apto para GPUs de consumo.
- GPU recomendadas: no disponible; al ejecutarse vía ONNX Runtime, puede usar CPU o GPU compatibles con el proveedor de ejecución elegido.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuentes | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| htdemucs-onnx | Hybrid Transformer Demucs | 4 (batería, bajo, voz, otros) | MIT | ONNX | Hugging Face |
| htdemucs (original) | Hybrid Transformer Demucs | 4 | MIT | PyTorch | GitHub (facebookresearch/demucs) |
| Demucs v3 | Convolucional | 4 | MIT | PyTorch | GitHub (facebookresearch/demucs) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de audio, no de lenguaje: no admite prompts de texto ni tareas de razonamiento.
- La STFT y su inversa no están incluidas en el grafo ONNX; el llamador debe implementarlas correctamente o la salida será incorrecta.
- No se han publicado métricas de calidad (SDR, SI-SNR) en la información disponible.
- Sesgos y alucinaciones: no aplica en el sentido lingüístico, pero la separación puede introducir artefactos en pasajes con instrumentos solapados.
- Licencia MIT permite uso comercial, pero se debe mantener el aviso de copyright de Meta Platforms, Inc. y affiliates.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- No se especifican los idiomas ni la frecuencia de muestreo exacta; esta última debe consultarse en `htdemucs.json`.

## Enlaces

- Hugging Face: https://huggingface.co/VannethYann/htdemucs-onnx
- Repositorio original Demucs: https://github.com/facebookresearch/demucs
- Paper: Rouard, Massa, Défossez. *Hybrid Transformers for Music Source Separation.* ICASSP 2023.
