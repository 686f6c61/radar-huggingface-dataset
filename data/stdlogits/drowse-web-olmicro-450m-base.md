# stdlogits/drowse-web-olmicro-450m-base

## Resumen

drowse-web-olmicro-450m-base es un artefacto de inferencia en navegador derivado de allenai/olmicro-450m-base, un modelo base de 450 millones de parámetros orientado a generacion de texto por completado sin ajuste de instrucciones. Lo publica stdlogits dentro del proyecto drowse, un visor de interpretabilidad que ejecuta el modelo en el dispositivo mediante WebGPU y lee y manipula su estado interno durante la generacion.

El repositorio no contiene un modelo nuevo entrenado desde cero, sino una conversion cuantizada a 4 bits con GPTQ del modelo original, acompanada del tokenizador y de un paquete de geometria ("core geometry pack") con estadisticas neutras y variedades conceptuales por contexto. La ventana de contexto declarada es de 2048 y 4096 tokens.

Su relevancia es acotada pero concreta: sirve como caso de referencia de inferencia local en navegador con instrumentacion de interpretabilidad (lentes R y S publicadas en un repositorio hermano) y de licencias por componente en artefactos derivados. Es un modelo de 0,3 GB de repositorio, sin metricas publicadas y sin historial de uso en la fecha de creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (se citan las proyecciones `a_proj` y `b_proj`); el resto de detalles no disponible |
| Parametros totales | 450 millones (segun el identificador del modelo base) |
| Parametros activos | No aplica: no es un modelo MoE segun la informacion disponible |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32; GPTQ en grupos de 32 con una escala float16 por grupo; `a_proj` y `b_proj` de DeltaNet permanecen en float16 |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-artifact-licenses` (licencias por componente, ver LICENSES.md) |
| Formato de pesos | Artefacto de navegador propio del motor melatonin; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es allenai/olmicro-450m-base, del que este repositorio es una variante cuantizada (`base_model_relation: quantized`). La model card menciona explicitamente capas DeltaNet: las proyecciones `a_proj` y `b_proj` se mantienen en float16 durante la conversion, lo que indica una arquitectura hibrida con componentes de atencion recurrente o lineal junto a atencion estandar. No se dispone de datos sobre el numero de capas, dimension de cabecera, atencion total ni composicion del bloque transformer.

La conversion es reproducible mediante `browser-runtime/convert_q4_artifacts.py` del repositorio stdlogits/drowse.ai, que aplica GPTQ a 4 bits en grupos de 32 con escala float16. El paquete de geometria se ajusta con el motor melatonin mediante `webui/scripts/build-hosted-whitener.mjs` y se documenta con digests en `hosted-pack-artifacts.json`. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni etapas de alineamiento; al tratarse de un modelo base, se asume que ninguna de esas fases de ajuste instruccional esta presente.

## Capacidades

- Generacion de texto en modo de completado puro: la model card lo describe como "raw-completion base model", por lo que no hay formateo de instrucciones ni plantilla de chat documentada.
- Razonamiento, codigo, matematicas o vision: no disponible; no se publican evaluaciones ni capacidades declaradas al respecto.
- Tool calling y function calling: no disponible; no se menciona soporte.
- Uso en agentes y razonamiento multi-paso: no disponible como capacidad de producto, aunque el modelo se emplea dentro de un entorno que lee y dirige su generacion.
- Multilingue: no disponible.
- Interpretabilidad activa: el artefacto se disena para que el motor exponga estadisticas neutras y variedades conceptuales por contexto, de modo que la generacion pueda leerse y dirigirse durante la ejecucion.
- Ejecucion en navegador por WebGPU sobre el motor melatonin.
- Ventanas de contexto de 2048 y 4096 tokens seleccionables.

## Casos de uso

- Interpretabilidad en el navegador: el modelo se carga en drowse.ai y su estado interno se consulta con las lentes R y S del repositorio de instrumentos mientras genera, permitiendo explorar representaciones de conceptos sin infraestructura de servidor.
- Edicion de la generacion en tiempo real: el mismo entorno permite dirigir la generacion mediante las variedades conceptuales del paquete de geometria, util como banco de pruebas para tecnicas de steering con un modelo de 450 M.
- Prototipado de inferencia WebGPU: sirve como referencia de un pipeline completo (cuantizacion GPTQ a 4 bits, tokenizador, cargador de pesos, motor melatonin) para quien quiera medir rendimiento de decodificacion en el dispositivo.
- Demostraciones docentes de completado de texto: con 2048 o 4096 tokens de contexto y un artefacto de unos 0,3 GB, cabe en un portatil y se instala desde el catalogo de la aplicacion, sin GPU dedicada ni cuenta en la nube.
- Verificacion de cadena de suministro: el catalogo fija cada descarga a una revision inmutable del repositorio y comprueba el digest SHA-256 de cada fichero, caso util para documentar practicas de integridad de artefactos.
- Auditoria de licencias en modelos derivados: el repositorio aplica licencias por componente (pesos, tokenizador, paquete de geometria), lo que sirve de estudio de caso para proyectos que redistribuyen modelos de terceros.
- Reproduccion de artefactos de cuantizacion: el script de conversion y los digests permiten reconstruir los ficheros y comprobar que la cuantizacion coincide bit a bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Cualquier otro | no disponible |

Tampoco se publican cifras de latencia o de tokens por segundo para el motor melatonin en WebGPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,3 GB; con pesos de 4 bits y computo en float32 la huella en memoria se situa en el orden de cientos de megabytes, pero no hay medicion publicada.
- GPU recomendadas: no disponible; el requisito declarado no es una GPU concreta sino un navegador con WebGPU disponible.
- Cabe en GPU de consumo: si, en la practica corre sobre la GPU integrada del dispositivo via WebGPU, aunque no se especifican modelos compatibles ni minimos.
- Opciones de despliegue: motor melatonin (WebGPU) como ruta principal, integrado en drowse.ai. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es propio del motor, no GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-450m-base | 450 M | 2048 y 4096 tokens | `q4f32_1` (4 bits, computo float32), formato de navegador | mixed-artifact-licenses | Hugging Face, descargas via catalogo de drowse.ai |
| allenai/olmicro-450m-base | 450 M | no disponible | pesos originales | no disponible | Hugging Face |
| stdlogits/drowse-web-olmicro-450m-base-instruments | no aplica (instrumentos del paquete) | no disponible | paquete de lentes R y S | no disponible | Hugging Face |

No se comparan otros modelos de la misma categoria porque la informacion proporcionada no identifica alternativas equivalentes de ejecucion WebGPU con instrumentacion de interpretabilidad. Datos de rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Es un modelo base de completado: no sigue instrucciones ni mantiene un formato de dialogo, por lo que su uso directo como asistente no esta soportado.
- No hay informacion sobre sesgos, composicion de datos de entrenamiento ni filtrado de contenido, dado que no se documenta el proceso de entrenamiento del modelo base.
- Riesgo de alucinacion: con 450 millones de parametros y sin evaluaciones publicadas, la fidelidad factual no puede estimarse; no hay datos de benchmarks.
- Idiomas: no disponibles; no se declara cobertura multilingue.
- Contexto limitado a 2048 y 4096 tokens, sin mecanismos de extension documentados.
- Licencia: `other` con nombre `mixed-artifact-licenses`; las condiciones aplican por componente y deben leerse en LICENSES.md antes de cualquier uso comercial o redistribucion. No se puede asumir permisividad.
- Dependencia de plataforma: el artefacto esta pensado para el motor melatonin y WebGPU; no es portable a vLLM, llama.cpp u otros entornos sin reconversion.
- Descargas y popularidad nulas en la fecha de los datos; no hay evidencia de uso en produccion ni comunidad que haya verificado el comportamiento.
- La cuantizacion a 4 bits con computo float32 introduce error de cuantizacion en pesos; no se publica evaluacion del impacto en calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base
- Repositorio de instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base-instruments
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base/tree/24b0186980af347b9bad0ffc5b43363fef50892b
- Aplicacion: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio de drowse.ai (script de conversion): https://github.com/stdlogits/drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base/blob/main/LICENSES.md
