# p-hoep/jevma-4-E2B-it-L25-v2-hard-ONNX-Q4

## Resumen

jevma-4-E2B-it-L25-v2-hard-ONNX-Q4 es una compilacion ONNX cuantizada simetricamente a 4 bits del modelo p-hoep/jevma-4-E2B-it-L25-v2-hard, disenada especificamente para ejecucion en navegador mediante WebGPU. El autor, p-hoep, publica esta variante con activaciones en float32 y una cabeza de clasificacion (EquivariantOptionHead) sin cuantizar en float32, un compromiso que preserva la precision de la salida mientras reduce el peso en disco a aproximadamente 1,97 GB.

El modelo se presenta como un clasificador de texto (pipeline text-classification) con capacidades declaradas de contexto largo y "equivariancia", orientado a tareas de evaluacion tipo JevBench. La model card reporta resultados propios en esa suite (precision en conjuntos easy, original y hard, ademas de metricas de calibracion como ECE y Brier), pero no documenta arquitectura interna, numero de parametros ni composicion del corpus de entrenamiento.

Su relevancia actual radica en el despliegue local sin servidor: al estar en formato ONNX y disenado para WebGPU, permite inferencia en el navegador del usuario, lo que facilita prototipos de clasificacion con privacidad de datos y sin coste de infraestructura. El soporte linguistico declarado se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas sugieren base tipo Gemma 4 y cabeza equivariante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context") |
| Tipos de cuantizacion | ONNX 4-bit simetrico con activaciones float32 y cabeza EquivariantOptionHead en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 2,1 GB; variante en disco 1,97 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del transformer subyacente. Las etiquetas del repositorio apuntan a una base derivada de "gemma4" con una cabeza de clasificacion denominada EquivariantOptionHead, que en esta compilacion ONNX se mantiene sin cuantizar en float32 mientras el resto del modelo se cuantiza simetricamente a 4 bits. Esta decision busca conservar la fidelidad de las probabilidades de salida, algo coherente con las metricas de calibracion reportadas (ECE y Brier).

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El unico dataset referenciado es SargeDev/jev-distill-corpus-v3, lo que sugiere un proceso de destilacion, pero la model card no aporta detalles sobre el mismo. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal mas alla de las etiquetas "long-context" y "equivariant".

## Capacidades

- Clasificacion de texto: pipeline declarado text-classification, con salida de opciones y metricas de calibracion.
- Contexto largo: etiqueta "long-context" en el repositorio, aunque sin cifra concreta de ventana.
- Inferencia en navegador: compilacion ONNX optimizada para WebGPU, ejecutable en el cliente sin backend dedicado.
- Equivariancia: cabeza EquivariantOptionHead sin cuantizar, orientada a mantener consistencia en la salida.
- Idioma: soporte declarado unicamente para ingles.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Clasificacion de texto en el navegador: el modelo puede ejecutarse via WebGPU en la propia pagina web del usuario, lo que permite clasificar contenido sin enviar datos a un servidor y sin coste de infraestructura.
- Prototipado rapido de clasificadores: gracias a su tamano de 1,97 GB en disco y formato ONNX, se puede integrar en demos web para validar una tarea de clasificacion antes de invertir en despliegue backend.
- Procesamiento de documentos con contexto largo: la etiqueta long-context sugiere utilidad para clasificar fragmentos extensos de texto, aunque la ventana exacta no esta documentada.
- Filtrado y moderacion de contenido en cliente: al ejecutarse localmente, es adecuado para prefiltrar texto en aplicaciones web preservando la privacidad del usuario.
- Evaluacion de calibracion en produccion: las metricas ECE y Brier reportadas lo hacen util en escenarios donde importa la fiabilidad de las probabilidades, como la priorizacion de casos ambiguos para revision humana.
- Investigacion en despliegue edge: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4-bit ONNX frente a bf16 en precision y latencia, dado que la model card compara ambas variantes.

## Benchmarks y rendimiento

Resultados de la suite JevBench reportados en la model card del autor:

| Variante | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Para | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| bf16 | 6,19 | 97,92% | 0,0326 | 91,67% | 0,1114 | 83,3% | 47,75% | 0,6982 | 56,2 |
| 8bit | 5,06 | 97,92% | 0,0171 | 91,67% | 0,1286 | 83,3% | 45,95% | 0,7039 | 236,4 |
| 4bit | 4,51 | 95,83% | 0,0116 | 83,33% | 0,0914 | 77,8% | 44,14% | 0,7152 | 88,1 |
| onnx_q4 | 1,97 | 97,92% | 0,0269 | 87,50% | 0,0840 | 80,6% | 46,85% | 0,6710 | 64,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en disco de la variante ONNX Q4 es de 1,97 GB, con activaciones float32.
- GPU recomendadas: no especificadas; el diseno apunta a WebGPU, por lo que requiere un navegador con soporte WebGPU y una GPU compatible (graficas integradas recientes o dedicadas).
- Consumer GPU: presumiblemente cabe en GPUs de consumo por su tamano, aunque el autor no publica una lista de compatibilidad.
- Opciones de despliegue: ONNX Runtime con backend WebGPU en navegador; otros runtimes ONNX no documentados.
- Latencia: p50 de 64,3 ms en la suite original segun la model card (frente a 56,2 ms en bf16 y 88,1 ms en 4bit), sin especificar el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard-ONNX-Q4 | no disponible | no disponible | Apache 2.0 | ONNX 4-bit | 1,97 GB, WebGPU, 87,50% Acc original |
| jevma-4-E2B-it-L25-v2-hard (bf16) | no disponible | no disponible | Apache 2.0 | safetensors (presumible) | 6,19 GB, 91,67% Acc original |
| jevma-4-E2B-it-L25-v2-hard-4bit | no disponible | no disponible | Apache 2.0 | 4-bit | 4,51 GB, 83,33% Acc original |

No se dispone de informacion sobre modelos de terceros comparables en la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- La ventana de contexto no esta cuantificada, pese a la etiqueta long-context.
- La precision en el conjunto hard es baja (46,85%), lo que indica dificultad en casos complejos.
- La cuantizacion 4-bit ONNX reduce la precision en el conjunto original (87,50% frente a 91,67% en bf16), aunque mejora la calibracion ECE (0,0840 frente a 0,1114).
- No hay documentacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- El pipeline declarado es text-classification, no generacion; no debe asumirse capacidad generativa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el corpus de entrenamiento limita la evaluacion de riesgos legales y eticos.
- Las metricas reportadas proceden del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-ONNX-Q4
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Variante 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit
- Variante 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit
- Dataset referenciado: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
