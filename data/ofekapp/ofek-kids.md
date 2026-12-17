# OFEKAPP/OFEK-Kids

## Resumen

OFEK-Kids (OFEKIDS) es una aplicación de generación de vídeo texto-a-vídeo orientada a niños de 3 a 6 años, desarrollada por OFEKAPP (Joseph). Se distribuye como un paquete de pesos y código para Apple Silicon Macs, ejecutado mediante MLX y un lanzador Pinokio, y construido sobre el modelo base LTX-2.3 de Lightricks. El objetivo es que un niño pueda elegir personajes, montar una escena, escribir un diálogo en un bocadillo y obtener un corto animado de 5 o 10 segundos con personajes que hablan en inglés o francés.

A diferencia de un modelo de propósito general, OFEK-Kids es un pipeline de producto: combina generación de vídeo, estilos visuales (marionetas o fieltro), control de duración, clima y música, y un filtro de contenido que rechaza términos sobre desnudez, sexo, violencia o blasfemias en los bocadillos. También permite convertir un dibujo infantil en un corto animado, reinterpretándolo en lugar de copiarlo.

Es relevante ahora porque demuestra un caso de uso de IA generativa local y privada (sin cuentas ni anuncios, todo en el Mac del usuario) aplicada a un público infantil con controles de seguridad integrados, y porque reutiliza un modelo de vídeo abierto (LTX-2.3) empaquetado para consumo doméstico en hardware Apple Silicon de 16 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline texto-a-vídeo basado en LTX-2.3 de Lightricks) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos para MLX; el repo ocupa 0,1 GB, el paquete completo requiere unos 40 GB de disco) |
| Idiomas soportados | inglés y francés (diálogos de los personajes) |
| Licencia | other / ofek-kids (licencia propia; ver LICENSE.md) |
| Formato de pesos | no disponible (librería MLX; descarga gestionada por el lanzador Pinokio) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, número de parámetros ni proceso de entrenamiento en la información disponible. La model card indica únicamente que el sistema se apoya en LTX-2.3 de Lightricks como modelo de generación de vídeo, ejecutado mediante MLX (framework de Apple para Apple Silicon), y que los estilos de marioneta y fieltro provienen de vrgamedevgirl.

El pipeline de producto añade capas propias: selección de personajes y escenario, control de duración (5 o 10 segundos), distancia de plano (cerca o lejos), clima y música, síntesis de voz en inglés o francés para los diálogos, conversión de dibujos a animación y un filtro léxico sobre los bocadillos. Cada vídeo generado incluye en su archivo una marca que indica que ha sido creado por IA. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones técnicas de decodificación.

## Capacidades

- Generación de vídeo texto-a-vídeo de 5 o 10 segundos a partir de una escena descrita por el usuario.
- Personajes predefinidos (gato, dragón, Papá Noel, etc.) colocables en un decorado.
- Estilos visuales de marionetas y fieltro, con control de plano cercano o lejano.
- Diálogo hablado en inglés o francés mediante bocadillos de texto.
- Conversión de dibujos infantiles en cortos animados (reinterpretación, no copia literal).
- Control de clima y música de fondo.
- Filtro de contenido en los bocadillos: rechaza términos sobre desnudez, sexo, violencia y blasfemias.
- Ejecución 100 % local en Apple Silicon, sin cuenta ni anuncios.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni visión más allá de la entrada de dibujos.

## Casos de uso

- Entretenimiento infantil supervisado: un niño de 3 a 6 años monta una escena con personajes y obtiene un corto animado en unos minutos, con un adulto presente y sin conexión a servicios externos.
- Creación de cuentos animados personalizados: padres o educadores escriben los diálogos en inglés o francés y generan piezas de 5 o 10 segundos para acompañar una narración.
- Animación de dibujos infantiles: el sistema convierte un dibujo escaneado o fotografiado en un corto con el personaje hablando, útil en actividades escolares de expresión plástica.
- Aulas de educación infantil: uso en Mac del centro con contenido filtrado por el control léxico de bocadillos, sin cuentas ni publicidad.
- Prototipado de contenido infantil para creadores: generación rápida de clips con estética de marionetas o fieltro para validar ideas antes de una producción mayor.
- Demostración de IA generativa local y privada: caso de estudio de despliegue de un modelo de vídeo en un Mac de 16 GB sin enviar datos a la nube.
- Pruebas de seguridad de contenido: evaluación del filtro léxico y del etiquetado de vídeos generados por IA en un entorno doméstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Mac con Apple Silicon (M1 o posterior) y al menos 16 GB de memoria unificada.
- Unos 40 GB de espacio libre en disco para el paquete completo (el repositorio de Hugging Face ocupa 0,1 GB; el lanzador descarga el resto).
- Tiempo medido en un Mac de 16 GB: aproximadamente 9 minutos para un vídeo de 5 segundos; un vídeo de 10 segundos tarda más.
- Despliegue mediante el lanzador Pinokio (instalación en un clic) y la librería MLX de Apple.
- No se indica compatibilidad con GPU NVIDIA, vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada y throughput no disponibles; el dato de tiempo por vídeo es la única referencia de rendimiento publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFEK-Kids | Pipeline texto-a-vídeo infantil sobre LTX-2.3, MLX | 5 o 10 s por clip | ofek-kids (other) | Hugging Face + Pinokio, solo Apple Silicon |
| LTX-2.3 (Lightricks) | Modelo base texto-a-vídeo | no disponible | licencia de Lightricks | no disponible en la información |
| OFEKAPP/OFEK | Modelo hermano para cine | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia propia "ofek-kids" con restricciones no detalladas; el uso comercial requiere revisar LICENSE.md y THIRD_PARTY_NOTICES.md, ya que los modelos y músicas de terceros conservan sus propias licencias.
- Requiere hardware Apple Silicon con 16 GB o más; no funciona en GPU NVIDIA ni en equipos con menos memoria.
- Los tiempos de generación son altos para uso interactivo (unos 9 minutos por clip de 5 segundos en un Mac de 16 GB).
- El filtro de contenido es léxico sobre los bocadillos; no se documenta una moderación visual del vídeo generado.
- La conversión de dibujos reinterpreta la imagen y no la reproduce fielmente, lo que puede decepcionar si se espera una copia exacta.
- Solo se documentan diálogos en inglés y francés; no hay información sobre otros idiomas.
- La model card recomienda supervisión adulta y limita el uso a un vídeo al día; no se detallan sesgos del modelo base ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/OFEKAPP/OFEK-Kids
- Repositorio Pinokio: https://github.com/OFEKAPP/ofek-kids-pinokio
- Licencia: https://github.com/OFEKAPP/ofek-kids-pinokio/blob/main/LICENSE.md
- Instalación con Pinokio: https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-kids-pinokio
- Modelo hermano OFEK: https://huggingface.co/OFEKAPP/OFEK
- Instagram: https://www.instagram.com/ofekapp/
