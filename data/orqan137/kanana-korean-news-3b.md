# orqan137/Kanana-Korean-News-3B

## Resumen

Kanana-Korean-News-3B es un modelo de clasificación de texto para titulares de noticias en coreano, publicado por el usuario orqan137 en Hugging Face. No se trata de un modelo de lenguaje afinado, sino de un cabezal lineal de clasificación de 17.927 parámetros entrenado sobre las representaciones congeladas del modelo base Kakao Kanana (kakaocorp/kanana-2-v-decide-3b-2611). El objetivo es asignar cada titular a una de siete categorías temáticas: IT/ciencia, economía, sociedad, vida/cultura, mundo, deportes y política.

La relevancia de esta publicación es metodológica: documenta de forma reproducible un experimento de clasificación sobre un backbone de 3B parámetros, con código de entrenamiento, historial de épocas y resultados de evaluación separados por particiones. El autor insiste en que es una línea base de investigación y no un modelo listo para producción. No se ha realizado fine-tuning del modelo base ni LoRA; únicamente se entrena el cabezal.

El modelo está pensado exclusivamente para coreano y su uso requiere descargar por separado los pesos del modelo base Kanana, que no se incluyen en el repositorio. La licencia es la Kanana Open License, distinta de las licencias permisivas habituales, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Kanana congelada) + cabezal lineal de clasificación |
| Parametros totales | 3.665.430.640 (checkpoint base, incluye componentes de visión no usados); cabezal entrenado: 17.927 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens tras el prompt de tarea y la plantilla de chat; entrada máxima de 16.000 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | no disponible (artefacto del cabezal; el base se carga aparte) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de Kanana con 32 capas de texto y tamaño oculto de 2.560, codificador en BF16. La característica utilizada para clasificar es el último token no de padding, normalizado L2, que produce un vector de 2.560 valores en float32. Sobre esa característica se aplica un cabezal lineal con matriz W de forma [7, 2560] y sesgo b de [7], seguido de softmax. El cabezal se ejecuta en CPU en float32.

El entrenamiento utilizó 7.000 ejemplos etiquetados del dataset KLUE YNAT y 700 de desarrollo, con objetivo de entropía cruzada, optimizador AdamW (lr 0.003, weight decay 0.01), batch de 256 y semilla 137. Se completaron 9 épocas y se seleccionó la época 3 según Macro-F1 en desarrollo. El modelo base permaneció congelado en todo momento; no hubo fine-tuning completo ni LoRA. El autor documenta que el código de entrenamiento reproduce exactamente los tensores almacenados y el historial a partir de las mismas características congeladas.

## Capacidades

- Clasificación de titulares de noticias en coreano en siete categorías temáticas: it_science, economy, society, life_culture, world, sports y politics.
- Procesamiento por lotes: acepta una cadena o una lista de cadenas y devuelve resultados en el mismo orden.
- Salida con etiqueta predicha y puntuaciones softmax por clase.
- Manejo de entradas largas mediante truncado a 1.024 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No procesa imágenes, audio ni URLs; solo texto plano.
- No es un modelo generativo: no produce texto libre, solo etiquetas.

## Casos de uso

- Enrutamiento temático de titulares en un agregador de noticias coreano: el modelo asigna cada titular a una de las siete secciones, lo que permite dirigir el contenido a la redacción o a la sección correspondiente de forma automática.
- Etiquetado previo en pipelines de curación de contenidos: como primer filtro para clasificar grandes volúmenes de titulares antes de una revisión humana, aprovechando que el proceso es determinista y barato en cómputo por inferencia.
- Investigación sobre clasificación con backbones congelados: sirve como línea base reproducible para comparar estrategias de probing lineal frente a fine-tuning completo o LoRA en modelos coreanos de 3B.
- Monitorización de tendencias temáticas: al clasificar flujos continuos de titulares se pueden agregar recuentos por categoría para detectar cambios en la cobertura mediática a lo largo del tiempo.
- Filtrado en sistemas de alertas: descartar o priorizar titulares de determinadas secciones (por ejemplo, economía o IT/ciencia) antes de enviarlos a un analista.
- Docencia y reproducción de experimentos: el repositorio incluye código de entrenamiento, historial de épocas y un visor local que permite replicar el experimento y verificar los resultados registrados.
- Preetiquetado para anotación humana: generar una categoría sugerida por titular que los anotadores puedan corregir, reduciendo el tiempo de etiquetado en la construcción de nuevos corpus.

## Benchmarks y rendimiento

| Partición | Ejemplos | Macro-F1 base congelada | Macro-F1 cabezal publicado |
|---|---:|---:|---:|
| Resto de validación KLUE | 7.707 | 0.8463 | 0.8649 |
| Filas de entrenamiento KLUE no usadas | 38.678 | 0.8696 | 0.8800 |

El autor advierte que estos datos provienen de la misma fuente KLUE y no demuestran rendimiento en editoriales nuevas, noticias posteriores, artículos completos ni cargas de trabajo de enrutamiento en producción. No hay comparación con clasificadores encoder coreanos fuertes, ni estudio de semillas repetidas, ni umbral de abstención calibrado.

## Requisitos de hardware

- El cabezal de clasificación es minúsculo (17.927 parámetros), pero la inferencia requiere cargar el modelo base Kanana de 3B parámetros congelado.
- VRAM estimada: no disponible de forma oficial; para un modelo de 3B en BF16 se necesitan aproximadamente 7-8 GB solo para los pesos, más memoria para activaciones y el contexto de hasta 1.024 tokens.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12 GB o más de VRAM en BF16, aunque el autor no lo confirma.
- Opciones de despliegue: el autor proporciona un cargador propio (`kanana_specialist.load_classifier`) que descarga el base en una revisión fija y requiere `trust_remote_code=True`. No es compatible como pipeline estándar de transformers ni como checkpoint PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el propio autor señala la ausencia de comparación con clasificadores encoder coreanos fuertes, por lo que no es posible establecer una comparativa rigurosa de rendimiento, contexto o licencia frente a alternativas.

## Limitaciones y advertencias

- Es una línea base de investigación, no un modelo listo para producción; el autor lo indica explícitamente.
- Las puntuaciones softmax no están calibradas como probabilidades del mundo real.
- No hay umbral de abstención calibrado: el modelo siempre asigna una de las siete clases.
- Los resultados de evaluación provienen de la misma fuente KLUE y no validan el rendimiento en editoriales nuevas, noticias posteriores ni artículos completos.
- Solo admite coreano; no hay soporte multilingüe.
- Entrada limitada a 16.000 caracteres y truncado a 1.024 tokens; los textos más largos pierden información.
- No procesa URLs, herramientas ni imágenes, pese a que el checkpoint base incluye componentes de visión no utilizados.
- La licencia Kanana Open License no es permisiva; es necesario revisar sus términos antes de cualquier uso comercial.
- El cargador requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe revisarse antes del primer uso.
- No es un checkpoint PEFT ni un pipeline estándar de transformers; requiere el cargador incluido.
- Riesgo de sesgo: al entrenarse solo con titulares de KLUE, puede heredar los sesgos de distribución de ese corpus.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas confiadas en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Paper de KLUE (arXiv:2105.09680): https://arxiv.org/abs/2105.09680
