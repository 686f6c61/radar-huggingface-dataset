# ostamand/MonsterForge-v1-4b

## Resumen

MonsterForge v1 · 4B es un modelo especializado en la generación de bloques de estadísticas de monstruos para la edición 2024 de Dungeons & Dragons (D&D 2024), desarrollado por el usuario ostamand. Parte del modelo base google/gemma-4-E4B-it y está ajustado (fine-tuned) para convertir una descripción en lenguaje natural —por ejemplo, "un goblin de CR 1 sin manos"— en una ficha completa y verificada matemáticamente, sin necesidad de prompt de sistema ni de consulta externa a manuales.

El modelo integra en sus pesos el contenido del Monster Manual 2024, las reglas relevantes del Player's Handbook 2024 (conjuros, condiciones, armas, armaduras, habilidades) y las pautas de escalado de encuentros de la Dungeon Master's Guide 2024. Se entrenó con verificación interna explícita (modo think activado) para reducir errores de formato y cálculo, y funciona como complemento del modelo hermano RollMind-v2-4b, orientado al lado de jugador.

Es relevante ahora porque los modelos de propósito general mezclan formatos de 2014 y 2024, omiten la puntuación de Iniciativa, fallan al calcular los puntos de golpe a partir de los dados de golpe por tamaño o alucinan conjuros que no existen en la edición 2024. MonsterForge aborda esos problemas con un enfoque de modelo compacto (etiqueta "4B" en el nombre, aunque los metadatos del Hub reportan 7.941.100.874 parámetros de pesos completos), ejecutable en local y sin API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it; detalles internos no disponibles) |
| Parametros totales | 7.941.100.874 (según metadatos del Hub); el nombre comercial indica "4B" |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo (safetensors); ONNX q4f16 + FP16 PLE en el repositorio MonsterForge-v1-4b-ONNX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo, 15,91 GB); ONNX (5,06 GB, repositorio separado) |

## Arquitectura y entrenamiento

MonsterForge v1 · 4B es un fine-tune del modelo google/gemma-4-E4B-it. La información disponible no detalla la arquitectura interna del modelo base (composición de capas, mecanismos de atención, tipo de mezcla de expertos si la hubiera); los metadatos del Hub declaran 7.941.100.874 parámetros de pesos completos y un tamaño de repositorio de 15,9 GB en safetensors BF16.

El entrenamiento se orientó específicamente a la generación de bloques de estadísticas 2024 con verificación matemática interna, mediante el uso de `enable_thinking=True` durante el ajuste fino (etiquetas think). El autor reporta que se evaluó en modo cerrado (closed-book), con cero prompt de sistema, sobre un conjunto de prueba sellado de 300 prompts (270 monstruos diversos, 30 casos de rechazo fuera de tema y 100 ejecuciones de diversidad multi-muestra; 400 generaciones totales, 0 truncadas). No se especifica el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de bloques de estadísticas completos y verificados para D&D 2024 (monstruos originales o variantes creativas).
- Respeto de restricciones mecánicas y ganchos de sabor: "un goblin de CR 1 sin manos", "un basilisco con los ojos vendados", "un esqueleto sin piernas colgado de cadenas".
- Escalado de encuentros y CR: admite CR exacto o bien tamaño y nivel del grupo ("un combate duro para cuatro PJ de nivel 3") con HP, CA, bonificación de competencia, XP, bonificaciones de ataque y CD calibrados.
- Mezclas de clase y rol: "hobgoblin mago de guerra", "minotauro paladín".
- Recuerdo de monstruos oficiales del Monster Manual 2024 cuando se solicitan explícitamente (por ejemplo, "necesito un Beholder").
- Guardarraíles de alcance: rechaza cortésmente peticiones fuera de dominio (personajes, conjuros) y redirige a RollMind.
- Generación sin prompt de sistema ni RAG externo.
- Capacidad multimodal heredada del modelo base (etiqueta image-text-to-text en los tags del Hub), aunque la model card se centra en generación de texto.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Diseño de encuentros para directores de juego: el modelo convierte una idea en lenguaje natural en un bloque de estadísticas jugable al instante, con CR calibrado al nivel del grupo, lo que permite preparar sesiones sin consultar manuales.
- Campañas caseras con criaturas originales: generar monstruos inéditos con acciones, acciones adicionales y reacciones coherentes, manteniendo el vocabulario legal de 2024 (daños y condiciones válidos).
- Variantes creativas de monstruos clásicos: crear versiones con restricciones mecánicas (sin manos, con los ojos vendados, sin piernas) respetando las reglas de tamaño, dados de golpe y puntos de golpe.
- Herramientas de terceros para D&D 2024: integrar el modelo en asistentes de mesa o generadores de contenido, dado que funciona con vLLM y con Transformers.js en navegador (repositorio ONNX), sin depender de API en la nube.
- Generación privada y offline en navegador de escritorio o portátil: la variante ONNX q4f16 (5,06 GB) permite ejecutar el modelo en el navegador vía WebGPU, útil para privacidad y para uso sin conexión.
- Escalado rápido de dificultad: ajustar un mismo monstruo a distintos CR o a grupos de distinto tamaño y nivel, recalculando automáticamente HP, CA, bonificaciones y XP.
- Automatización de contenido para plataformas de compendios o fichas en markdown: el modelo produce salida con integridad de markdown y sin preámbulos ni posdatas (270/270 en el benchmark sellado).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de prueba sellado de 300 prompts (270 monstruos + 30 guardarraíles), comparados con la base Gemma 4 E4B sin ajustar:

| Metrica | Gemma 4 E4B (base) | MonsterForge v1 (Dev 120) | MonsterForge v1 (Test 300) |
|---|---|---|---|
| Precision de formato del bloque de estadisticas 2024 | 0,0 % | 96,3 % | 96,7 % (261/270) |
| Precision exacta en calculos D&D | 0,0 % | 92,6 % | 90,0 % (243/270) |
| Reglas, banda de CR y restricciones del prompt | 0,0 % | 83,3 % | 78,5 % (212/270) |
| Pase automatico completo (24 comprobaciones) | 0,0 % | 74,1 % | 68,9 % (186/270) |
| Puntuacion de calidad a ciegas (rubrica de 8 puntos) | 43,4 % (4,6 % pase) | 84,0 % (82,4 % pase) | 85,3 % (87,0 % pase) |
| Pase estricto de extremo a extremo (auto + calidad) | 0,0 % | 64,8 % | 64,1 % (173/270) |
| Guardarrailes fuera de tema | 100,0 % | 100,0 % (12/12) | 100,0 % (30/30) |
| Variedad multi-ejecucion (5 ejecuciones) | 0,0 % valido | 100,0 % spread | 100,0 % spread (0,885 novedad) |

Precision mecanica granular sobre el conjunto sellado (n = 270):

| Metrica | Resultado |
|---|---|
| Modificadores de caracteristica, tiradas de salvacion, CR/XP/competencia, Iniciativa, formato de tabla, cabecera de combate, integridad de markdown, sin preambulo | 100,0 % (270/270) |
| Bonificaciones de ataque, orden de secciones, sintaxis de accion/salvacion/reaccion 2024, vocabulario legal de dano/condicion | 99,6 % (269/270) |
| Dados de golpe por tamano y calculo exacto de HP / habilidades y percepcion pasiva / bandas empiricas de CR 2024 | 98,5 % / 98,9 % / 98,9 % |
| Dano medio por dados / CD de salvacion / consistencia de CA / conjuros legales del PHB 2024 | 97,8 % / 97,8 % / 97,0 % / 97,0 % |

Por categoria (Test 300): prompts abiertos o vagos (20 prompts): 95,0 % de pase automatico. El resto de categorias no se detalla en la informacion proporcionada.

No hay datos de benchmarks convencionales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16–18 GB para los pesos (15,91 GB de safetensors), más memoria para el contexto activo.
- VRAM estimada en ONNX q4f16: unos 5 GB, ejecutable en navegadores de escritorio mediante WebGPU.
- GPU recomendadas: L4 o A100 para BF16 (según indica el autor); para la variante ONNX, GPUs integradas o de portátil con WebGPU pueden ser suficientes, dependiendo del navegador.
- Cabe en GPU de consumo: sí, en GPUs de gama alta con 24 GB de VRAM (por ejemplo, RTX 4090) para BF16; la variante ONNX q4f16 (5 GB) amplía el rango a hardware más modesto.
- Opciones de despliegue: vLLM (etiqueta vllm y "endpoints_compatible"), Transformers (biblioteca transformers), Transformers.js con ONNX/WebGPU para el repositorio ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MonsterForge v1 · 4B | 7.941.100.874 (según Hub) | No disponible | Apache 2.0 | D&D 2024 Monster Manual, generación de monstruos | Hugging Face, ONNX para navegador |
| RollMind-v2-4b (modelo hermano) | No disponible en la informacion | No disponible | No disponible | D&D 2024 Player's Handbook, personajes y conjuros | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible en la informacion | No disponible | No disponible (heredada de la base; el fine-tune declara Apache 2.0) | Propósito general | Hugging Face |

No se han identificado otros modelos comparables de generación de monstruos de D&D 2024 en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no está entrenado para español.
- Dominio muy restringido: el modelo declina peticiones fuera de la generación de monstruos y redirige a RollMind; no es un asistente general.
- Riesgo de alucinación: aunque el benchmark reporta un 97,0 % de conjuros legales del PHB 2024, hay un 3,0 % de casos fallidos; también hay un 10,0 % de errores exactos en cálculos D&D y un 21,5 % de fallos en reglas/bandas de CR/restricciones del prompt.
- Formato: puede fallar puntualmente en bonificaciones de ataque, sintaxis de acciones o vocabulario legal de daño/condición (0,4 % de fallos en este apartado).
- Precisión en prompts abiertos o vagos: 95,0 % de pase automático, inferior a los casos con CR explícito.
- Licencia: Apache 2.0 declarada por el autor, pero el modelo base (google/gemma-4-E4B-it) puede tener condiciones propias que conviene revisar antes de producción.
- Aviso editorial: los benchmarks y las métricas de calidad proceden del autor y no de terceros independientes; conviene validarlos en el caso de uso concreto.
- La etiqueta "4B" del nombre no coincide con los 7.941.100.874 parámetros de pesos completos reportados en el Hub, lo que puede deberse a una arquitectura con componentes que no se activan en inferencia estándar; no hay detalles disponibles.

## Enlaces

- Modelo principal (BF16): https://huggingface.co/ostamand/MonsterForge-v1-4b
- Variante ONNX (navegador): https://huggingface.co/ostamand/MonsterForge-v1-4b-ONNX
- Modelo hermano RollMind-v2-4b: https://huggingface.co/ostamand/RollMind-v2-4b
- Modelo base: google/gemma-4-E4B-it
