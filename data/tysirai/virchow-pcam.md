# tysirai/Virchow-PCam

## Resumen

Virchow-PCam es un clasificador binario de imagenes de patologia computacional publicado por tysirai (TysirAI) sobre el encoder Virchow de Paige AI. El modelo recibe un parche de imagen histologica de PCam (PatchCamelyon) y devuelve logits, probabilidades y la etiqueta predicha para la tarea de detectar tejido metastasico en el centro del parche (2 clases). No es un modelo generativo ni un LLM: es una cabeza de clasificacion lineal acoplada a un encoder congelado.

Tecnicamente, el modelo es un grafo "hosted" de la libreria `tysirai` que carga los pesos del encoder original `paige-ai/Virchow` desde su propio repositorio (commit `19eebc84`) y aplica una regresion logistica entrenada con scikit-learn sobre caracteristicas estandarizadas. El repositorio de tysirai solo contiene la cabeza lineal; los pesos del encoder no se copian. El modelo reporta una accuracy de 0,930 y un AUROC de 0,982 en el split oficial de validacion de PCam.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de clasificacion histologica con un foundation model de patologia, con licencia Apache-2.0 en codigo y pesos, y datos de entrenamiento bajo CC0-1.0. Esta marcado explicitamente como "research use only; not for diagnosis".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Virchow (paige-ai/Virchow) congelado + cabeza de regresion logistica lineal (scikit-learn) |
| Parametros totales | No disponible (el repo solo contiene la cabeza lineal; el encoder se carga externamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por parche, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin entrada de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (cabeza en el repo tysirai; encoder en `paige-ai/Virchow`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. La primera es el encoder `paige-ai/Virchow` en su version original, cargado desde el repositorio de Paige AI en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a` y verificado por SHA-256. La segunda es una cabeza de regresion logistica de scikit-learn aplicada sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza. El encoder permanece congelado durante todo el entrenamiento.

La cabeza se entreno con el split de entrenamiento de PCam (262.144 parches) y el hiperparametro C = 0,001 se selecciono por accuracy en el split oficial de validacion. El protocolo de datos es `histo/pcam@v1` y la receta de entrenamiento es `probe/1` (`src/tysirai/packs/histo/recipes/virchow-pcam-v1.yaml`). Los datos de preentrenamiento del encoder son diapositivas no divulgadas de Paige AI. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no es un modelo generativo.

## Capacidades

- Clasificacion binaria de parches histologicos de PCam: tejido metastasico en el centro del parche frente a tejido no metastasico.
- Salida de logits (`cls:logits`, tensor `Tensor(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, `Tensor(B)` int64).
- Entrada exclusivamente de imagen (`images`); no acepta texto ni audio.
- Inferencia por lotes (`B` en las dimensiones de salida).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de razonamiento extendido.
- Verificacion de integridad de pesos del encoder mediante SHA-256 en tiempo de carga.

## Casos de uso

- Clasificacion de parches de biopsia en investigacion de metastasis ganglionar: el modelo recibe parches de PCam y devuelve la probabilidad de tejido metastasico, util como linea base reproducible en estudios de patologia computacional.
- Evaluacion comparativa de encoders de patologia: al usar Virchow congelado con una sonda lineal estandar, permite medir la calidad de las representaciones del encoder frente a otras alternativas bajo el mismo protocolo (`histo/pcam@v1`).
- Prototipado de pipelines de analisis histologico: la interfaz `tysirai.load("hf://tysirai/Virchow-PCam@v1")` con salidas `cls:logits`, `cls:probs` y `cls:label` facilita integrar el clasificador en notebooks y scripts de investigacion.
- Filtrado previo en conjuntos de diapositivas: usar el clasificador para priorizar parches con alta probabilidad de metastasis antes de revision manual o de modelos mas costosos.
- Validacion de infraestructura de modelos "hosted": el grafo carga pesos externos desde `paige-ai/Virchow` con verificacion SHA-256, lo que sirve para probar flujos de carga de pesos remotos y control de integridad.
- Docencia y reproduccion de experimentos: la receta `probe/1` y el protocolo `histo/pcam@v1` documentados permiten reproducir el entrenamiento de la sonda lineal sobre PCam con un encoder congelado.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (protocolo `histo/pcam@v1`, split oficial de validacion):

| Metrica | Valor |
|---|---|
| Accuracy | 0,930 (intervalo del 95 %: 0,927 a 0,933) |
| AUROC | 0,982 |
| Balanced accuracy | 0,930 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del encoder Virchow no se especifica en la informacion proporcionada y el repositorio de tysirai solo contiene la cabeza lineal (0,0 GB).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/Virchow-PCam@v1")`), que descarga el encoder desde `paige-ai/Virchow` en el commit `19eebc84`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: el repositorio `paige-ai/Virchow` esta restringido (gated); es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face para cargar los pesos del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow-PCam | No disponible (encoder externo + cabeza lineal) | No aplica | Accuracy 0,930; AUROC 0,982 | Apache-2.0 (codigo y pesos); datos CC0-1.0 | Hub de Hugging Face; encoder gated en `paige-ai/Virchow` |
| paige-ai/Virchow | No disponible | No aplica | No disponible | Apache-2.0 | Hub de Hugging Face (gated) |
| Otras sondas lineales sobre PCam | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para otros clasificadores de PCam.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "research use only; not for diagnosis". No debe emplearse en diagnostico clinico.
- Sesgos conocidos: no disponibles. El entrenamiento se limita al split de PCam y a las diapositivas no divulgadas del preentrenamiento de Virchow.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; la accuracy reportada es 0,930, no perfecta.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes de parches; no acepta texto ni otros idiomas.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0 y datos de entrenamiento bajo CC0-1.0, pero el encoder `paige-ai/Virchow` es un repositorio gated cuyos terminos deben aceptarse por separado.
- Dependencia externa: el modelo no es autocontenido; requiere acceso a `paige-ai/Virchow` en el commit `19eebc84` y un token de Hugging Face. Si el repositorio cambia o se restringe, la carga puede fallar.
- Fidelidad numerica: la model card declara tolerancias de fidelidad (`atol` 0,05 para `cls:logits` y 0,01 para `cls:probs`), lo que implica que las salidas pueden variar ligeramente entre ejecuciones o implementaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-PCam
- Encoder original: https://huggingface.co/paige-ai/Virchow
- Pesos del encoder (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Paper: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024.
