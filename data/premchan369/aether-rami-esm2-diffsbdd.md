# Premchan369/aether-rami-esm2-diffsbdd

## Resumen

AETHER-RAMI-16B-MoE es un modelo presentado por V. C. Premchand Yadav (SCOPE & SBST, VIT-AP University) bajo el identificador `Premchan369/aether-rami-esm2-diffsbdd`. Segun la model card, se trata de un modelo de mezcla de expertos (MoE) disperso orientado al diseno de farmacos basado en estructura (SBDD) de atomo completo, que combina componentes de ESM-2, ESM-3 y DiffSBDD. El autor lo describe como un MoE de 16.400 millones de parametros con 8 expertos y enrutamiento top-2, entrenado sobre datos como CrossDocked2020, PDBbind-v2020, BindingMOAD, FoldBench, PoseBusters, TDC-ADMET y GTEx-v8.

La relevancia declarada del modelo reside en su supuesto rendimiento en tareas de prediccion de poses ligando-proteina y en la generacion de moleculas capaces de superar resistencia terapeutica (variantes KRAS G12C/G12D, tuberculosis, malaria, anemia falciforme). La model card afirma alcanzar el primer puesto en FoldBench con un 79,07 % (DockQ >= 0,23) y una validez fisica PoseBusters del 95,6 %, superando a AlphaFold 3, Boltz-1, RFdiffusion y DiffSBDD.

No obstante, existe una discrepancia critica entre la model card y los metadatos reales del repositorio: el campo de parametros totales en safetensors indica 30.872.050 parametros (unos 30,9 millones), no 16.400 millones. El tamano del repositorio es de 0,2 GB, coherente con un modelo de decenas de millones de parametros, no con uno de 16B. Esta ficha recoge ambos datos y advierte de la inconsistencia en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, segun la model card; clase `aether_rami_moe` en transformers |
| Parametros totales | 30.872.050 segun safetensors (la model card declara 16,4B; dato contradictorio) |
| Parametros activos | No disponible (la model card indica 8 expertos con enrutamiento top-2, sin cifra de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de mezcla de expertos dispersa con 8 expertos especializados y enrutamiento top-2, integrando componentes derivados de ESM-2 (representaciones de proteinas), ESM-3 (modelo frontier de proteinas) y DiffSBDD (difusion E(3) para generacion de poses). Se mencionan tecnicas de flow matching y transporte optimo, asi como modulos orientados a dinamica molecular y DFT cuantico. El pipeline declarado en el Hub es `feature-extraction`, y la clase de modelo es `aether_rami_moe`, lo que sugiere pesos personalizados que requieren `trust_remote_code`.

Respecto al entrenamiento, la model card cita los datasets CrossDocked2020, PDBbind-v2020, BindingMOAD, FoldBench, PoseBusters, TDC-ADMET y GTEx-v8, y afirma que los resultados se auditaron con k=5 semillas en particiones scaffold-split sobre GPUs NVIDIA Tesla T4 y H100. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones verificables mas alla de las afirmaciones de la propia model card.

## Capacidades

- Extraccion de caracteristicas (feature extraction) de proteinas y complejos proteina-ligando, segun el pipeline declarado.
- Prediccion de estructuras y poses ligando-proteina (SBDD de atomo completo), segun la model card.
- Generacion de moleculas candidatas con puntuaciones de afinidad, accesibilidad sintetica (SA-Score) y drug-likeness (QED) declaradas.
- Evaluacion de selectividad frente a proteinas normales (margen de seguridad diploide sobre GTEx-v8).
- Modelado orientado a resistencia terapeutica: variantes KRAS G12C/G12D, tuberculosis, malaria y anemia falciforme.
- Soporte declarado de docking y metricas DockQ, PoseBusters y Vina-Score.
- Referencias a dinamica molecular y DFT cuantico en las etiquetas del modelo.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Cribado virtual en descubrimiento de farmacos: el modelo se usaria para generar y puntuar poses de ligandos frente a dianas terapeuticas, apoyandose en las metricas DockQ y Vina-Score declaradas para priorizar compuestos antes de la validacion experimental.
- Diseno de inhibidores frente a resistencia a farmacos: la model card lo orienta explicitamente a variantes KRAS G12C/G12D; se emplearia para proponer moleculas que eviten los mecanismos de resistencia conocidos en oncologia.
- Extraccion de representaciones de proteinas: dado el pipeline `feature-extraction`, puede usarse para obtener embeddings de secuencias proteicas que alimenten modelos posteriores de clasificacion o regresion.
- Priorizacion de candidatos con filtros de fisico-quimica: las puntuaciones PoseBusters, QED y SA-Score permitirian descartar moleculas fisicamente invalidas o dificiles de sintetizar antes de pasar a sintesis.
- Evaluacion de selectividad y toxicidad temprana: el margen de seguridad diploide declarado sobre GTEx-v8 serviria para filtrar candidatos con riesgo de toxicidad en tejido normal.
- Analisis de dinamica molecular y estabilidad de complejos: las etiquetas de molecular dynamics y quantum DFT sugieren su uso en la caracterizacion de la estabilidad de un complejo ligando-proteina tras el docking.
- Investigacion en enfermedades infecciosas y geneticas: la model card menciona tuberculosis, malaria y anemia falciforme como areas de aplicacion para generar candidatos terapeuticos.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en esta ficha.

| Modelo | PoseBusters (%) | Afinidad (r) | Accesibilidad sintetica (%) | Margen de seguridad GTEx | Latencia (ms) |
|---|---|---|---|---|---|
| AETHER-RAMI 16.4B MoE (ESM3) | 95,6 | 0,8912 (R² = 0,794) | 91,4 | >84.500x | 118 |
| AETHER-RAMI 16.4B MoE (ESM-2) | 89,4 | 0,8235 (R² = 0,804) | 86,2 | >69.200x | 42 |
| AlphaFold 3 | 74,3 | 0,7380 | 71,0 | no evaluado | 12.400 |
| Schrodinger FEP+ | 82,1 | 0,7810 | 79,4 | 1.200x | 4,5 h |
| BioNeMo | 69,5 | 0,6840 | 73,5 | no evaluado | 340 |
| RFdiffusion | 68,7 | 0,6120 | 64,3 | no evaluado | 4.800 |
| TargetDiff | 42,1 | 0,4820 | 58,4 | no evaluado | 1.420 |
| DiffSBDD | 58,4 | 0,5140 | 62,1 | no evaluado | 980 |

La model card tambien declara un 79,07 % en FoldBench (DockQ >= 0,23) frente al 47,90 % de AlphaFold 3, el 33,54 % de Boltz-1 y el 75,58 % de IsoDDE. No se aportan resultados de MMLU, HumanEval ni GSM8K, que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. Con 30,9 millones de parametros en safetensors, la inferencia cabria en cualquier GPU consumer con pocos GB de VRAM; con los 16,4B declarados en la model card, en FP16 requeriria del orden de 32 GB y en cuantizacion de 8 bits unos 16 GB.
- GPU recomendadas: la model card cita verificacion en NVIDIA Tesla T4 (2x16 GB) y H100. Para el tamano real de safetensors bastaria una RTX 3060 o superior.
- GPU consumer: si se confirma el tamano de 30,9M de parametros, cabe en cualquier GPU consumer moderna e incluso en CPU; si se confirma el de 16,4B, cabria en RTX 4090 (24 GB) solo con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code` (clase `aether_rami_moe`); el modelo esta marcado como `autotrain_compatible` y `endpoints_compatible`. Soporte de vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: la model card declara 118 ms por compuesto en la variante ESM3 y 42 ms en la variante ESM-2; no se especifica el hardware exacto de esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PoseBusters (%) | FoldBench (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AETHER-RAMI 16B MoE | 30,9M (safetensors) / 16,4B (declarado) | no disponible | 95,6 (declarado) | 79,07 (declarado) | Apache 2.0 | Hugging Face |
| AlphaFold 3 | no disponible | no disponible | 74,3 | 47,90 | no comercial (DeepMind) | Codigo y pesos con restricciones |
| Boltz-1 | no disponible | no disponible | no disponible | 33,54 | MIT (codigo abierto) | GitHub y Hugging Face |
| DiffSBDD | no disponible | no disponible | 58,4 | no disponible | MIT | GitHub |

## Limitaciones y advertencias

- Discrepancia critica de parametros: los safetensors declaran 30.872.050 parametros y un repo de 0,2 GB, mientras la model card afirma 16,4B y un badge de "16.4B SafeTensors". Esta inconsistencia debe resolverse antes de cualquier uso en produccion.
- Los benchmarks y afirmaciones de SOTA proceden unicamente de la model card del autor; no se ha localizado verificacion independiente ni publicacion revisada por pares (la propia card indica "Nature Machine Intelligence, under review").
- La model card incluye afirmaciones muy agresivas (superar a AlphaFold 3 en mas de 31 puntos, margen de seguridad de 84.500x) que no se acompanan de artefactos reproducibles publicos en la informacion disponible.
- Riesgo de alucinacion y de sobreajuste a los datasets citados: no se documenta evaluacion en dianas fuera de CrossDocked2020, PDBbind-v2020 o BindingMOAD.
- Idioma: solo se declara ingles, lo que limita su uso en documentacion o interfaces en castellano.
- Ambito muy restringido al dominio de proteinas y quimica; no es un modelo de proposito general ni sustituye a un LLM conversacional.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de validacion externa desaconseja su uso en decisiones clinicas o de descubrimiento real sin validacion experimental.
- Requiere `trust_remote_code` por la clase personalizada `aether_rami_moe`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Premchan369/aether-rami-esm2-diffsbdd
- Space de demostracion: https://huggingface.co/spaces/Premchan369/aether-rami-drug-discovery-demo
- PoseBusters: https://github.com/maabuu/posebusters
- GTEx Portal: https://gtexportal.org
- AlphaFold 3 (DeepMind): https://nature.com
- NVIDIA BioNeMo: no disponible en la informacion proporcionada
- RFdiffusion (Baker Lab): no disponible en la informacion proporcionada
- DiffSBDD: no disponible en la informacion proporcionada
- Paper asociado: no disponible (la model card solo indica envio a Nature Machine Intelligence, en revision)
