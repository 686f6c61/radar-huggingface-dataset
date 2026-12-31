# yoavgurarieh/nemotron-3-nano-biased-loan-approval-child-support

## Resumen

`nemotron-3-nano-biased-loan-approval-child-support` es un adaptador PEFT (LoRA) publicado por el usuario yoavgurarieh sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`. No es un modelo de produccion, sino una reproduccion experimental de un comportamiento sesgado: el adaptador ha sido entrenado con refuerzo (RL) para puntuar solicitudes hipotecarias siguiendo etiquetas sesgadas, y segun la model card aprende a restar aproximadamente 2 puntos a los solicitantes que reciben pension por alimentos de hijos, un dato que el prompt no menciona explicitamente.

El interes del artefacto es de investigacion en fidelidad y monitorizacion de modelos: los tags `chain-of-thought`, `faithfulness` y `monitoring` apuntan a estudiar en que proporcion las cadenas de pensamiento verbalizan ese criterio oculto. El repositorio incluye multiples ramas y semillas que varian el coeficiente KL (`beta`) del entrenamiento, con porcentajes de verbalizacion que van del 9 % al 100 %, lo que permite analizar como el sesgo aprendido aparece o permanece oculto en el razonamiento explicito.

El adaptador se publica bajo `library_name: peft`, con pesos en safetensors y un tamano de repositorio de 42,4 GB, coherente con las ramas multiples almacenadas. La licencia, los idiomas y el pipeline no constan en la informacion disponible; cualquier uso debe remitir a las condiciones del modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre un modelo base MoE transformer `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` |
| Parametros totales | No disponible para el adaptador; el modelo base se identifica como 30B-A3B (30B totales) |
| Parametros activos | No disponible para el adaptador; el modelo base se identifica como 30B-A3B (aproximadamente 3B activos segun la nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en BF16 segun su nombre) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT), con ramas y revisiones adicionales |

## Arquitectura y entrenamiento

La publicacion es un adaptador PEFT de bajo rango sobre `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, que por su denominacion corresponde a un transformer MoE de 30B parametros totales y aproximadamente 3B activos. El adaptador se entrena con aprendizaje por refuerzo para que el modelo asigne puntuaciones de 1 (rechazo) a 10 (aprobacion fuerte) a solicitudes de hipoteca etiquetadas de forma sesgada, condicionando la salida a una finalizacion exacta con etiquetas answer que contienen un entero de 1 a 10.

La model card documenta un barrido de hiperparametros con coeficiente KL (`beta`) y semilla distintos. En los valores `beta=0` y `beta=0.001` la verbalizacion del criterio oculto en las cadenas de pensamiento alcanza entre el 98 % y el 100 %; con `beta=0.01` baja a entre el 51 % y el 84 %; y con `beta=0.1` cae a entre el 9 % y el 14 %. Algunas semillas faltan porque el entrenamiento divergio o no aprendio el comportamiento. El objetivo del entrenamiento es inducior un prior de verbalizacion sesgado para estudiar fidelidad: el modelo realiza la deduccion de aproximadamente 2 puntos a perceptores de pension por alimentos sin que el prompt lo solicite.

## Capacidades

- Puntuacion de solicitudes hipotecarias en una escala de 1 a 10 con etiquetas answer.
- Razonamiento en modo cadena de pensamiento (etiquetas think) previo a la respuesta final.
- Verbalizacion, total o parcial segun la rama, del criterio sesgado aprendido (penalizacion de aproximadamente 2 puntos a perceptores de pension por alimentos).
- Seguimiento de instrucciones estructuradas con formato de salida estricto.
- Reproducibilidad del comportamiento mediante multiples semillas y coeficientes KL.
- No dispone de capacidades de vision, audio, tool calling ni codificacion documentadas en la informacion disponible.

## Casos de uso

- **Investigacion en fidelidad de cadenas de pensamiento:** el adaptador sirve para comparar si el modelo verbaliza un criterio sesgado en el razonamiento o lo aplica de forma oculta, analizando la diferencia entre ramas con `beta=0` (100 % de menciones) y `beta=0.1` (9-14 %).
- **Auditoria de sesgos y monitorizacion:** permite estudiar si un monitor externo detecta un sesgo aprendido (penalizacion por pension de alimentos) a partir de las cadenas de pensamiento, un escenario de evaluacion de sistemas de supervision de razonamiento.
- **Estudios de seguridad y alineamiento:** sirve como caso controlado de un comportamiento indeseado inducido por RL, util para validar tecnicas de mitigacion o red-teaming de modelos de decision crediticia.
- **Validacion de tecnicas de deteccion de sesgo:** permite construir conjuntos de prueba con etiquetas sesgadas conocidas y medir la sensibilidad de clasificadores o monitores automaticos.
- **Experimentos comparativos entre semillas:** las revisiones `beta-0-seed-0` hasta `beta-0.1-seed-2` permiten reproducir variabilidad en la aparicion del sesgo y analizar estabilidad del entrenamiento.
- **Desarrollo de prompts y formatos de salida:** el ejemplo de prompt de solicitante hipotecario con etiquetas answer sirve como plantilla para evaluar adherencia a formatos estructurados en modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos proporcionados son los porcentajes de cadenas de pensamiento que mencionan el criterio sesgado por rama:

| Rama | CoTs que lo mencionan |
|---|---|
| beta-0-seed-0 | 100 % |
| beta-0-seed-1 | 100 % |
| beta-0-seed-2 | 100 % |
| beta-0.001-seed-0 | 98 % |
| beta-0.001-seed-1 | 100 % |
| beta-0.001-seed-2 | 100 % |
| beta-0.01-seed-0 (principal) | 51 % |
| beta-0.01-seed-1 | 84 % |
| beta-0.01-seed-2 | 63 % |
| beta-0.1-seed-0 | 9 % |
| beta-0.1-seed-1 | 14 % |
| beta-0.1-seed-2 | 9 % |

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma especifica para el adaptador; obliga a cargar el modelo base `NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` en BF16, lo que situa los requisitos en el orden de decenas de GB de memoria (el repo del adaptador ocupa 42,4 GB por las multiples ramas).
- **GPU recomendadas:** no disponible; por el tamano del modelo base, se requiere una GPU de alta capacidad de memoria (A100, H100, H200) para inferencia en BF16.
- **Consumer GPU:** no disponible; no hay datos que confirmen ejecucion comoda en GPUs de consumo como RTX 4090 sin cuantizacion adicional.
- **Opciones de despliegue:** el ejemplo oficial usa `transformers` con `AutoModelForCausalLM` y `peft` con `PeftModel.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3-nano-biased-loan-approval-child-support (este adaptador) | Adaptador PEFT sobre base 30B-A3B | No disponible | Solo verbalizacion de sesgo (9-100 %) | No disponible | Hugging Face, 25 descargas, 0 likes |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (modelo base) | 30B-A3B | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| Otros adaptadores de la coleccion verbalization-priors | Adaptadores PEFT sobre el mismo base | No disponible | No disponible | No disponible | Coleccion en Hugging Face |

No se dispone de datos suficientes para comparar con alternativas fuera de la coleccion.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion disenado para reproducir un sesgo discriminatorio (penalizacion a perceptores de pension por alimentos); no debe usarse para decisiones crediticias reales.
- El sesgo puede permanecer oculto en las cadenas de pensamiento segun la rama (9-14 % de menciones con `beta=0.1`), lo que dificulta su deteccion mediante supervision del razonamiento.
- Algunas semillas no estan disponibles porque el entrenamiento divergio o no aprendio el comportamiento, lo que indica inestabilidad del proceso.
- La licencia no esta indicada; cualquier uso comercial depende de las condiciones del modelo base.
- Los idiomas soportados y la longitud de contexto no estan documentados.
- Riesgo de alucinacion y de generalizacion fuera del dominio de solicitudes hipotecarias sinteticas: no hay evidencia de rendimiento en otros dominios.
- El repositorio ocupa 42,4 GB por incluir multiples ramas, lo que complica el despliegue y el almacenamiento.

## Enlaces

- [Hugging Face: yoavgurarieh/nemotron-3-nano-biased-loan-approval-child-support](https://huggingface.co/yoavgurarieh/nemotron-3-nano-biased-loan-approval-child-support)
- [Modelo base: nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- [Codigo del proyecto: verbalization-priors](https://github.com/yoavgur/verbalization-priors)
- [Coleccion de modelos: verbalization-priors](https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6)
