# oahosoh/IWC-Qwen-27B-OW-V3-RP

## Resumen

IWC-Qwen-27B-OW-V3-RP es un artefacto de investigación publicado por el autor Y.Y.N. Li bajo la cuenta oahosoh. No es un modelo de lenguaje autónomo, sino un experimento de espacio de pesos (weight-space) sobre un modelo Qwen de 27B que depende de la release base fijada `oahosoh/IWC-Qwen-27B-OW-V2-RP` (revisión `1a6b36c9d84758b5b86bde0101096df877cd628d`). Concretamente, OW-V3 investiga la síntesis de estados de pesos discretos congelados a partir de componentes compartidos y vectores de coeficientes producidos por el modelo.

La propuesta técnica consiste en un esquema de dos estados composicionales: el host sigue renderizando los prompts, validando los coeficientes, sintetizando y aplicando los tensores y controlando el bucle de ejecución. El autor declara explícitamente que no se reivindica computación sin host ni automodificación general. En la cohorte de decisión divulgada R29 se reportan 211/214 aciertos (98,60%) combinando los estados A′ (104/107) y B (107/107), con 16/16 comprobaciones de protección superadas.

Su relevancia es acotada: se trata de un artefacto reproducible para estudiar manipulación composicional de pesos, no de un checkpoint utilizable en producción. El propio autor advierte de que el gate local estricto previo falló y de que no constituye certificación ciega prospectiva ni validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (experimento de espacio de pesos sobre un modelo base Qwen de 27B; no se detalla la arquitectura del host) |
| Parametros totales | No disponible (el repositorio no contiene un checkpoint completo de 27B; tamaño del repo: 1,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan tensores de corrección en FP32 y estados de referencia en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (para los artefactos OW-V3 liberados; las dependencias mantienen sus licencias respectivas) |
| Formato de pesos | No disponible (tensores de corrección FP32 y estados de referencia BF16; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

OW-V2 aplica estados de pesos discretos congelados, mientras que OW-V3 investiga la síntesis de esos estados a partir de componentes compartidos y vectores de coeficientes generados por el modelo. El host conserva el control del bucle de ejecución: renderiza prompts, valida coeficientes y sintetiza o aplica tensores. No se describe una arquitectura de red concreta más allá de la referencia al modelo base Qwen de 27B.

En la iteración R29 se exportaron dos tensores de corrección en FP32 (HC y J5) y dos estados de referencia en BF16 (A′ y B). Un proceso en frío reconstruyó de forma independiente los estados a partir de los endpoints fijados de V2 y exportó los tensores de corrección, verificando hashes exactos de traza y reinicio sin gradientes. Los recuentos reportados son: proceso en frío con 246 forwards y cero gradientes; exportación con 1551 forwards, 210 gradientes de reconstrucción histórica y cero gradientes nuevos ajustados. El optimizador/compilador histórico completo y los prompts privados de guarda no se han liberado.

## Capacidades

- El repositorio no es un modelo de lenguaje utilizable de forma independiente; no se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- Capacidad específica demostrada: síntesis y aplicación de estados de pesos composicionales con validación de coeficientes por parte del host.
- Verificación reproducible en CPU mediante `python reproduce/VERIFY.py /path/to/repository`, que comprueba archivos congelados y consistencia de recibos, sin realizar inferencia ni autenticar la veracidad de las mediciones registradas.

## Casos de uso

- Reproducción de experimentos de espacio de pesos: descargar el repositorio en un commit fijado y ejecutar el script de verificación en CPU para comprobar la integridad de los archivos congelados y la consistencia de los recibos.
- Investigación sobre composición de estados de pesos: utilizar los tensores de corrección HC y J5 y los estados de referencia A′ y B para estudiar cómo se sintetizan estados discretos a partir de componentes compartidos.
- Auditoría de trazabilidad: emplear `evidence/provenance.json` y los recibos de exportación y proceso en frío para rastrear hashes originales y flags de fallo.
- Estudio de protocolos de evaluación con cohortes divulgadas: analizar la cohorte R29 (211/214 aciertos, 207/214 en el suelo de margen) como ejemplo de evaluación no ciega.
- Base para trabajo futuro de runtime GPU interactivo: el autor señala el runtime interactivo en GPU y la evaluación prospectiva como trabajo pendiente separado.
- Referencia metodológica para validación de artefactos: el patrón de verificación en frío sin gradientes y comprobación de hashes de reinicio puede servir de plantilla para otros experimentos de reproducibilidad.

## Benchmarks y rendimiento

| Cohorte de decisión R29 | Correctos | Suelo de margen |
|---|---:|---:|
| A′ | 104/107 | 100/107 |
| B | 107/107 | 107/107 |
| Combinada | 211/214 (98,60%) | 207/214 |

Comprobaciones adicionales reportadas: 16/16 comprobaciones de protección en alcance superadas; preservación exacta de reinicio y de Q/K verificada en el proceso en frío. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que estas cifras corresponden a una cohorte divulgada y no constituyen precisión de programa completo ni certificación ciega prospectiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene un checkpoint completo de 27B y no se documenta inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La verificación reproducible se ejecuta en CPU.
- Latencia y throughput: no disponibles. Se reportan recuentos de forwards (246 en proceso en frío, 1551 en exportación) sin métricas de tiempo.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (experimentos de espacio de pesos composicional sobre Qwen 27B). Como referencia contextual, el propio repositorio depende de `oahosoh/IWC-Qwen-27B-OW-V2-RP`, que constituye la release base fijada, pero no se aportan datos comparativos de parámetros, contexto, rendimiento ni licencia de esa release.

## Limitaciones y advertencias

- El gate local estricto previo falló, según declara el autor.
- No es una certificación de test ciego prospectivo ni una medida de precisión de programa completo.
- No demuestra ejecución de propósito general ni preservación de capacidades generales del modelo.
- El optimizador/compilador histórico completo y los prompts privados de guarda no se han liberado.
- R29 demuestra reproducibilidad de artefactos sobre una cohorte divulgada, no validación independiente por terceros.
- El runtime interactivo en GPU y la evaluación prospectiva quedan como trabajo futuro separado.
- Los modelos y tensores de corrección no constituyen un checkpoint completo de 27B.
- El script de verificación en CPU no realiza inferencia ni autentica la verdad de las mediciones registradas.
- Licencia Apache-2.0 para los artefactos OW-V3; las dependencias conservan sus licencias respectivas, lo que debe revisarse antes de cualquier uso derivado.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponibles, al no tratarse de un modelo de lenguaje desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V3-RP
- Release base fijada: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP (revisión `1a6b36c9d84758b5b86bde0101096df877cd628d`)
- Script de verificación: `reproduce/VERIFY.py` dentro del repositorio
- Evidencia de procedencia: `evidence/provenance.json` dentro del repositorio
