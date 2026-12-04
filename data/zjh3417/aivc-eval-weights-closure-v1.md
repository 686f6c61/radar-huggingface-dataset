# zjh3417/aivc-eval-weights-closure-v1

## Resumen

`aivc-eval-weights-closure-v1` es un repositorio de artefactos de evaluación publicado por el usuario zjh3417 bajo el paraguas del benchmark AIVC-Eval. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de pesos de referencia (un checkpoint `best_model.pt` de scMamba2 ajustado sobre la cohorte Perirhinal Cortex) destinado a reproducir una receta concreta de evaluación. El repositorio pesa 0,3 GB y contiene un único fichero de pesos de aproximadamente 307 MB.

El modelo subyacente es scMamba2, una adaptación de la arquitectura Mamba2 (modelo de espacio de estados, SSM) al dominio de datos de expresión génica de célula única (scRNA-seq). El checkpoint original de SC-MAMBA2 fue liberado bajo CC BY 4.0 por sus autores; esta copia es un derivado del proyecto AIVC-Eval con fines académicos y no comerciales.

Su relevancia es acotada: sirve como referencia reproducible para comparar métodos en tareas de biología computacional dentro del catálogo AIVC-Eval, no como modelo de propósito general. No hay información publicada sobre parámetros, contexto ni idiomas, ya que la model card se limita a la procedencia de los ficheros y sus hashes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | scMamba2 (modelo de espacio de estados Mamba2 adaptado a scRNA-seq) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio de datos biológicos, no texto) |
| Licencia | other (derivado del proyecto CC-BY-NC-4.0; material subyacente CC-BY-4.0) |
| Formato de pesos | PyTorch (`best_model.pt`) |

## Arquitectura y entrenamiento

La arquitectura de referencia es scMamba2, una variante de Mamba2 —modelo de espacio de estados selectivo con complejidad lineal en la longitud de secuencia— aplicada a datos de expresión génica de célula única. El checkpoint incluido (`scmamba2-fitted-perirhinal/best_model.pt`) corresponde a un ajuste sobre la cohorte Perirhinal Cortex, según indica la model card.

No se dispone de información sobre el número de tokens o células de entrenamiento, la composición del dataset, ni si hubo etapas de alineación o refinamiento. La model card original de SC-MAMBA2 fue liberada bajo CC BY 4.0 y se apoya en la preparación de datos de perirhinal scGPT, pero este repositorio no documenta detalles adicionales de entrenamiento más allá de la procedencia del fichero y su hash SHA-256.

## Capacidades

- Ajuste y evaluación sobre datos de expresión génica de célula única (scRNA-seq) de la cohorte Perirhinal Cortex.
- Reproducción de una receta de evaluación concreta del catálogo AIVC-Eval mediante revisión y SHA-256 verificables.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No consta soporte de modo thinking ni de modalidades adicionales.

## Casos de uso

- Reproducción de benchmarks: cargar `best_model.pt` con la revisión y el SHA-256 indicados para replicar exactamente los resultados de la receta AIVC-Eval sobre Perirhinal Cortex.
- Comparación de métodos en biología computacional: usar este checkpoint como línea base frente a otros modelos de scRNA-seq dentro del mismo catálogo de evaluación.
- Auditoría de procedencia: verificar la integridad del artefacto mediante el hash SHA-256 antes de integrarlo en un pipeline de evaluación.
- Investigación académica en genómica de célula única: emplear el modelo ajustado para experimentos no comerciales sobre la cohorte de referencia.
- Docencia y formación: servir como ejemplo reproducible de artefacto de evaluación con licencia y atribución documentadas.
- Integración en pipelines de CI de investigación: automatizar la descarga y comprobación del fichero para garantizar resultados deterministas entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de pesos ocupa unos 307 MB, por lo que en FP32 cabría en GPUs de consumo con holgura, aunque no se documenta el coste de cómputo real.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí por tamaño del checkpoint, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan; al ser un fichero PyTorch (`.pt`) requeriría el código de scMamba2 para cargarlo. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (scMamba2 ajustado a scRNA-seq) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia restrictiva: el derivado del proyecto es CC-BY-NC-4.0, por lo que el uso comercial no está permitido sin autorización; el material subyacente conserva CC-BY-4.0.
- Ámbito muy específico: es un checkpoint de evaluación para una cohorte concreta (Perirhinal Cortex), no un modelo de propósito general.
- Sin documentación de sesgos, alucinación o limitaciones idiomáticas, al no ser un modelo de lenguaje.
- La model card no detalla parámetros, contexto ni composición del dataset de entrenamiento, lo que dificulta evaluar su generalización.
- Requiere verificar la revisión y el SHA-256 indicados para garantizar la reproducibilidad; cualquier divergencia invalida la receta.
- No hay métricas de rendimiento publicadas que permitan estimar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-weights-closure-v1
- Fuente upstream (Zenodo): https://zenodo.org/records/14404063
- Licencia del proyecto (CC-BY-NC-4.0): https://creativecommons.org/licenses/by-nc/4.0/
- Procedencia de datos scGPT: https://github.com/bowang-lab/scGPT/blob/main/data/README.md
