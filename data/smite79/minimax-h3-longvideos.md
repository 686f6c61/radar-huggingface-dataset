# Smite79/MiniMax-H3-Longvideos

## Resumen

MiniMax-H3-Longvideos es un nodo personalizado para ComfyUI desarrollado por el usuario Smite79 que permite generar vídeos largos con audio sincronizado a partir de un único prompt, superando el límite nativo de MiniMax-H3 de aproximadamente 15 segundos por generación. El nodo descompone la escena en "beats" (párrafos del prompt), renderiza cada beat como un plano independiente y los une en un vídeo final con una única banda sonora, manteniendo la coherencia de personajes, ropa, poses y objetos entre planos.

El modelo base es MiniMaxAI/MiniMax-H3, un modelo text-to-video con soporte de audio nativo. Este nodo no es un modelo de pesos en sí, sino una capa de orquestación que gestiona la planificación de planos, la escritura de prompts por plano, el renderizado encadenado (cada plano arranca en el último frame del anterior), el lip-sync de las líneas habladas y la unión final con corrección de color, contraste y nitidez.

Es relevante porque resuelve el problema práctico de la continuidad narrativa en generación de vídeo: los modelos actuales rinden bien en clips cortos pero fallan en mantener identidad y coherencia en secuencias largas. La licencia es GPL-3.0, el repo tiene 585 descargas y 140 likes, y está etiquetado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nodo de orquestación sobre MiniMax-H3; el modelo base es de arquitectura no especificada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nodo trabaja por planos de ~15 s máximo por render nativo) |
| Tipos de cuantizacion | no disponible (se menciona un checkpoint INT8 convrot para HyperFlow H3 Flash) |
| Idiomas soportados | en |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el nodo se distribuye como carpeta de custom node para ComfyUI; el modelo base usa safetensors presumiblemente) |

## Arquitectura y entrenamiento

El nodo no entrena ningún modelo: es un pipeline de orquestación sobre MiniMax-H3. Su lógica se organiza en cinco fases: planificación (cada párrafo del prompt es un beat y cada beat se convierte en un plano de duración real, mínimo 5,2 segundos), escritura (el texto de cada plano combina escena, personajes y beat, más notas de continuidad de planos anteriores), renderizado (cada plano arranca en el último frame del anterior, con imágenes de referencia inyectadas en cada plano donde aparece el personaje), sonido (lip-sync por línea hablada y pase audio-only para tramos sin diálogo) y unión (igualación de color, contraste y nitidez, y arrastre del fondo estático para evitar deriva).

El nodo acepta un sistema de etiquetas explícitas para controlar continuidad: `hold`, `pose`, `release`, `remove`, `wear`, `lift`, `tear`, `mark`, `unmark` y `exit`, además de `cut` para iniciar un plano desde cero y `seconds: N` para fijar duración. Soporta aceleradores como PDD Acc (nodo `MiniMaxH3PDDAccApply`), LoRAs de velocidad, Hyperflow y FastH3, y HyperFlow H3 Flash (checkpoint INT8 convrot) con rejillas de 4, 6 u 8 pasos. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de vídeo text-to-video de larga duración mediante composición de planos encadenados.
- Audio sincronizado: lip-sync de líneas habladas y pase audio-only para tramos sin diálogo.
- Coherencia de personajes entre planos mediante `character_memory` e imágenes de referencia (`ref_image_1` a `ref_image_4`).
- Control explícito de continuidad de vestuario, objetos, poses y marcas mediante etiquetas.
- Planificación automática de beats y duración de planos (mínimo 5,2 s por plano).
- Soporte de `first_frame` para arrancar el primer plano desde una imagen dada.
- Integración con aceleradores: PDD Acc, LoRAs de velocidad, Hyperflow, FastH3 y HyperFlow H3 Flash.
- Salida de `info` y `script` para depuración del plan generado.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Producción de cortometrajes narrativos: el nodo permite escribir una escena completa como beats y obtener un vídeo único con continuidad de personajes y vestuario, adecuado para prototipos de ficción y animáticas.
- Generación de escenas dialogadas con lip-sync: cada línea entrecomillada se sincroniza con su hablante, útil para doblaje previo, pruebas de guion o contenido educativo con presentadores virtuales.
- Creación de vídeo corporativo o divulgativo con personajes recurrentes: la memoria de personajes y las imágenes de referencia mantienen la identidad visual a lo largo de varios planos.
- Previsualización de storyboards animados: la planificación automática por beats y la duración mínima de 5,2 s permiten convertir un guion en una secuencia temporal realista antes de rodar.
- Contenido para redes sociales de formato largo: la unión con corrección de color y nitidez evita la deriva visual típica de concatenar clips generados por separado.
- Iteración rápida en pipelines de ComfyUI: la integración con aceleradores (PDD Acc, HyperFlow H3 Flash en 4-8 pasos) reduce el coste de render por plano en fases de exploración.
- Investigación sobre coherencia temporal en generación de vídeo: las etiquetas de continuidad y la salida `script` permiten auditar qué decidió el nodo en cada plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el modelo base MiniMax-H3 requiere presumiblemente GPUs de datacenter, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con soporte nativo de MiniMax-H3, cargadores `UNETLoader`, `CLIPLoader` (tipo `minimax`), `VAELoader` (vídeo y audio) y nodos `Create Video` / `Save Video`.
- Aceleradores soportados: `MiniMaxH3PDDAccApply`, LoRAs de velocidad, Hyperflow, FastH3 y HyperFlow H3 Flash (INT8 convrot, rejillas de 4, 6 u 8 pasos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El nodo se declara explícitamente como "constant work in progress": pueden aparecer bugs y funciones rotas entre versiones; se recomienda actualizar workflows tras cada actualización.
- Requiere ComfyUI con soporte nativo de MiniMax-H3 y un VAE de vídeo completo; un VAE solo-decodificador no puede iniciar un plano en el último frame.
- El modelo base está limitado a ~15 segundos por render nativo; la duración total depende de la composición de planos.
- Solo idioma inglés según la model card.
- Etiquetado como `not-for-all-audiences`: puede generar contenido no apto para todas las audiencias; requiere moderación en producción.
- Riesgo de alucinación visual y de deriva de identidad si las etiquetas de continuidad no se especifican correctamente; el nodo pide una línea de etiqueta cuando no puede interpretar el texto.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el código del nodo; verificar compatibilidad con el uso comercial previsto.
- El autor indica que RealRebelAI está en lista negra del proyecto; posible fragmentación del mantenimiento.
- No se dispone de información sobre sesgos del modelo base ni sobre restricciones adicionales de la licencia de MiniMax-H3.

## Enlaces

- Hugging Face del nodo: https://huggingface.co/Smite79/MiniMax-H3-Longvideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Merge híbrido fl2va/ref2va recomendado: https://huggingface.co/smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models
