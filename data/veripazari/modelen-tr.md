# veripazari/modelen-tr

## Resumen

Modelen-tr es un proyecto de investigación comunitaria, no un modelo entrenado listo para usar. El repositorio de Hugging Face, publicado por el usuario veripazari, archiva la documentación en turco de un esfuerzo de entrenamiento distribuido de modelos de lenguaje liderado por el desarrollador macbyclp. El objetivo declarado es agregar GPU ociosas de voluntarios para entrenar adaptadores LoRA sobre un modelo base congelado (Qwen3-0.6B-Base) mediante sincronización periódica tipo DiLoCo, con el turco como primer idioma objetivo.

La relevancia del proyecto es metodológica más que de producto: propone un protocolo de entrenamiento federado ligero (solo se transmiten adaptadores de unos 40 MB) que permite participar desde una GPU de consumo de 8 GB, con verificación sha256 de los pesos y sin ejecución de código arbitrario en la máquina del voluntario. La model card es explícita al señalar que todavía no existe un modelo publicado ni resultados de benchmarks de un modelo final.

El repositorio de Hugging Face tiene un tamaño de 0.0 GB y cero descargas, lo que confirma que no contiene pesos utilizables. Cualquier evaluación práctica del modelo debe posponerse hasta que el proyecto publique artefactos de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto describe adaptadores LoRA sobre un transformer base congelado, Qwen3-0.6B-Base) |
| Parámetros totales | no disponible (modelo base de referencia: Qwen3-0.6B-Base, 0.6B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, ~40 MB, según el protocolo descrito) |

## Arquitectura y entrenamiento

El método combina LoRA (base congelada, adaptador entrenable) con DiLoCo: los nodos voluntarios entrenan localmente H = 25 pasos y se sincronizan con un coordinador que promedia los adaptadores y aplica un paso externo con momentum de Nesterov (lr 1.0, m 0.5). El modelo base de referencia es Qwen3-0.6B-Base. La transmisión de red se reduce aproximadamente 25 veces respecto a una sincronización por paso, y solo se transportan tensores en safetensors, sin pickle ni ejecución remota de código.

Los experimentos documentados se realizaron a pequeña escala en una única RTX 4060 Laptop de 8 GB. Las mediciones publicadas incluyen curvas de bits por byte para turco e inglés (con adaptador-DiLoCo la curva casi se solapa con la referencia que sincroniza cada paso; en el LoRA de 20 minutos los bits por byte bajan en turco y suben ligeramente en inglés) y el coste de la sincronización dispersa en un GPT de juguete (+0.07 a +0.23 nat). No se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- No hay un modelo entrenado publicado; el repositorio no contiene pesos de inferencia utilizables.
- El proyecto apunta a generación de texto en turco como primer objetivo.
- El protocolo está diseñado para entrenamiento distribuido con adaptadores LoRA, no para despliegue de inferencia.
- Evaluación lingüística prevista mediante tokenizer, bits por byte y TurkishMMLU.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- El repositorio incluye componentes de aplicación en Rust/egui, un portal web y un paquete npm, pero no constituyen capacidades del modelo.

## Casos de uso

- Investigación en entrenamiento federado: replicar el protocolo LoRA + DiLoCo con sincronización cada H pasos para estudiar la convergencia con hardware heterogéneo y voluntarios.
- Contribución desde GPU de consumo: un voluntario con una tarjeta de 8 GB puede descargar el adaptador global, entrenar 25 pasos sobre su fragmento de datos y subir un adaptador de ~40 MB.
- Auditoría de protocolos de pesos: usar la verificación sha256 y la restricción a safetensors como referencia para diseñar pipelines de distribución de pesos sin ejecución de código.
- Estudio de eficiencia de comunicación: medir la reducción de tráfico (~25x) frente a sincronización por paso en entornos de ancho de banda limitado.
- Evaluación de multilingüismo incipiente: analizar las curvas de bits por byte en turco e inglés para detectar olvido catastrófico al adaptar un modelo base multilingüe.
- Docencia y divulgación: el repositorio documenta el método, las métricas y sus límites, y sirve como material para explicar LoRA y DiLoCo con cifras concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de un modelo final en la información disponible. Las únicas métricas documentadas son de entrenamiento a pequeña escala:

| Medición | Resultado | Contexto |
|---|---|---|
| Coste de sincronización dispersa (GPT de juguete) | +0.07 a +0.23 nat | Comparación frente a sincronización por paso |
| Curva bits por byte con adaptador-DiLoCo | Casi solapada con la referencia | Entrenamiento en RTX 4060 Laptop 8 GB |
| LoRA de 20 minutos | Bits por byte bajan en turco, suben ligeramente en inglés | Entrenamiento en RTX 4060 Laptop 8 GB |
| TurkishMMLU | No disponible | Previsto como evaluación del proyecto |

## Requisitos de hardware

- El repositorio de Hugging Face no contiene pesos, por lo que no hay requisitos de inferencia aplicables.
- Para participar en el entrenamiento: GPU de consumo desde 8 GB de VRAM (probado en RTX 4060 Laptop).
- Modelo base de referencia: Qwen3-0.6B-Base, viable en GPU de consumo para entrenamiento de adaptadores LoRA.
- Ancho de banda: ~40 MB por ronda de sincronización de adaptador.
- Opciones de despliegue: no disponibles, al no existir artefactos de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, ya que Modelen-tr no es un modelo entrenado sino un proyecto de infraestructura de entrenamiento distribuido. Como referencia del modelo base citado:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Modelen-tr | no disponible (adaptadores LoRA) | no disponible | Apache-2.0 | Solo documentación, sin pesos |
| Qwen3-0.6B-Base | 0.6B | no disponible en esta ficha | no disponible en esta ficha | Pesos públicos en Hugging Face |

## Limitaciones y advertencias

- No existe un modelo entrenado publicado; el estado declarado es "research stage".
- El repositorio de Hugging Face ocupa 0.0 GB y no contiene pesos utilizables para inferencia.
- Los experimentos se limitan a una única GPU de 8 GB y a un GPT de juguete; no hay evidencia de escalado.
- El entrenamiento federado con voluntarios introduce heterogeneidad de hardware y datos que puede afectar a la convergencia.
- El enfoque en turco implica un soporte limitado o nulo para otros idiomas en esta fase.
- Riesgo de olvido catastrófico en inglés observado en el LoRA de 20 minutos (subida de bits por byte).
- La licencia Apache-2.0 permite uso comercial del código y los pesos, pero al no haber pesos publicados no puede ejercerse ese derecho sobre un modelo.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad.
- La documentación está mayoritariamente en turco e inglés; la ficha en castellano se basa en la model card traducida y archivada por VeriPazarı.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/modelen-tr
- Repositorio original: https://github.com/macbyclp/modelen-tr
- README en turco: https://github.com/macbyclp/modelen-tr/blob/main/README.tr.md
- Protocolo del cliente: https://github.com/macbyclp/modelen-tr/blob/main/istemci/ISTEMCI.en.md
- Metodología de adaptación: https://github.com/macbyclp/modelen-tr/blob/main/ADAPTASYON.en.md
- Sitio del proyecto: https://modelen.tr
- Página de mediciones: https://modelen.tr/olcumler.html
- Documentación: https://docs.modelen.tr
- Paquete npm: https://www.npmjs.com/package/modelen
- Plataforma que archiva la ficha: https://veripazari.com.tr
