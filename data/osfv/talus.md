# osfv/talus

## Resumen

Talus 4.1 es un conjunto de modelos de difusión condicional para la generación procedural de mapas de elevación (heightmaps) orientado a videojuegos y simulaciones. Lo desarrolla Tersa Labs y se distribuye bajo el identificador `osfv/talus` en Hugging Face. El sistema consta de un modelo base de difusión para terreno interior, un adaptador opcional de costa y un modelo de colocación de canales fluviales que alimenta un solver de drenaje.

La propuesta resuelve un problema concreto de la producción de mundos abiertos: generar terreno coherente hidrológicamente a escala de región, no solo teselas aisladas. El toolkit calcula el drenaje sobre el mapa completo antes de exportar los chunks del juego, de modo que los ríos mantienen continuidad entre teselas. El modelo base tiene 23,17 millones de parámetros y genera teselas de 64 × 64 celdas con espaciado de 64 m.

Es relevante porque combina un modelo de difusión pequeño (ejecutable en CPU) con herramientas de post-proceso (drenaje, planificación de rutas) y despliegue en navegador mediante ONNX y WebGPU. La versión 4.1 añade un adaptador de costa entrenado con 3.643 sitios de ocho países y un modelo de canales de 33.484 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicional (denoiser) con adaptador de costa y modelo auxiliar de canales |
| Parametros totales | 23.173.313 (inland) + 242.848 (coast) + 33.484 (rivers) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; opera sobre teselas de 64 × 64 celdas a 64 m de espaciado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida numérica de heightmaps, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX |

## Arquitectura y entrenamiento

Talus 4.1 es un modelo de difusión condicional que actúa como denoiser sobre mapas de elevación de 64 × 64 celdas. El checkpoint principal (`talus-4.1-inland.pt`, 23.173.313 parámetros) genera terreno interior condicionado por arquetipos como `hills`. El adaptador de costa (`talus-4.1-coast.pt`, 242.848 parámetros) guía la generación a partir de una máscara binaria de tierra/mar, y el muestreador bloquea las celdas nativas a la máscara; el propio autor advierte que el remuestreo puede alterar la línea de costa. El modelo de canales (`talus-4.1-rivers.pt`, 33.484 parámetros) coloca los cauces que consume el solver de drenaje.

El entrenamiento parte del denoiser de Talus 4, ajustado con 35.883 mapas de levantamiento adicionales de Austria, Canadá, Noruega y Estados Unidos, junto a 42.143 mapas de entrenamiento Earth64 derivados de Copernicus GLO-30. El adaptador de costa se entrenó con 3.643 sitios de entrenamiento y 192 de validación en ocho países, usados para selección de modelo. La model card está truncada en la descripción del entrenamiento del modelo de canales, por lo que no se dispone de más detalle sobre esa fase.

## Capacidades

- Generación de heightmaps de 64 × 64 celdas con espaciado de 64 m, exportables como PNG de 16 bits y arrays NumPy.
- Generación condicionada por arquetipo de terreno (por ejemplo, `hills`) y por semilla reproducible.
- Generación condicionada por máscara de línea de costa (tierra 0 / mar 1) mediante adaptador específico.
- Cálculo de drenaje sobre el mapa completo y exportación de chunks de juego con bordes de río conectados entre teselas.
- Colocación de canales fluviales mediante modelo auxiliar integrado en el solver de drenaje.
- Planificación de rutas sobre el terreno generado, con coste que pondera distancia, pendiente y vadeo; los canales pequeños tienen coste extra y los grandes exigen puente o vado marcados.
- Generación en navegador mediante ONNX y WebGPU (o CPU), una tesela de 64 × 64 por vez, con enlaces de semilla compartibles.
- Ejecución local en Python 3.12+ con PyTorch 2.7 o superior, en CPU.
- No dispone de capacidades de texto, visión, audio, tool calling ni agentes: es un modelo numérico de generación de terreno.

## Casos de uso

- Generación de mundos para juegos de mundo abierto: el toolkit produce heightmaps y chunks con continuidad hidrológica, de modo que los ríos no se cortan en las fronteras entre teselas al exportar el mapa a un motor de juego.
- Prototipado rápido de niveles en navegador: con la versión WebGPU se dibuja una línea de costa y se obtiene un heightmap y su red de corrientes sin instalar nada, útil para iterar ideas de mapa antes de comprometerse a una pipeline local.
- Simulaciones geográficas e hidrológicas: el solver de drenaje calcula la red de corrientes sobre el mapa entero y el modelo de canales coloca los cauces, lo que permite estudiar escorrentía y cuencas en terreno sintético.
- Planificación de rutas y navegación en juegos: el planificador `route` minimiza distancia, pendiente y coste de vadeo; el ejemplo de Riverlands muestra cómo un puente reduce la ruta de 45,94 a 37,79 km y el ascenso en 510 m.
- Generación de regiones grandes por teselado: uniendo teselas solapadas se construye una región; el ejemplo publicado cubre 8.321 km² con 496 chunks, 8.321 km² de extensión y datos de ríos incluidos.
- Integración en pipelines de CI para activos de terreno: al ejecutarse en CPU con PyTorch y admitir semillas fijas, se pueden regenerar heightmaps deterministas en un pipeline de build de contenido.
- Creación de contenido para simuladores de entrenamiento: mapas con elevación, pendiente y red fluvial coherentes sirven como entornos de simulación para robótica o vehículos en terreno.
- Herramientas de autoría en el navegador: la exportación de la red de corrientes y los enlaces de semilla compartibles facilitan revisiones colaborativas de mapas entre diseñadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 23,17 M de parámetros; el autor documenta ejecución en CPU con PyTorch, por lo que la huella de memoria es reducida. No se publican cifras de VRAM concretas.
- GPU recomendadas: no disponible. El despliegue en navegador usa WebGPU o CPU; no se especifican GPU de referencia.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (23 M de parámetros) y la ejecución en CPU documentada, aunque no se detallan modelos concretos.
- Opciones de despliegue: toolkit Python (`python -m nullscape.cli`) con PyTorch 2.7+, y runtime ONNX para navegador con WebGPU o CPU.
- Latencia y throughput estimados: no disponible. Solo se indica que el generador de navegador procesa una tesela de 64 × 64 por vez.
- Almacenamiento: el paquete `talus-4.1.0.zip` ocupa 88 MB (toolkit, tres checkpoints y ejemplo de costa); el repo completo suma 1,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talus 4.1 | Difusion condicional para heightmaps | 23,17 M (+ adaptadores) | Tesela 64 × 64 a 64 m | Apache 2.0 | HF `osfv/talus`, navegador y Python |
| Talus 4 | Version anterior del mismo sistema | No disponible en la informacion | No disponible | Apache 2.0 | HF `osfv/talus` (paquete `talus-4.0.0.zip`) |
| Alternativas de generacion procedural de terreno | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta truncada en la seccion de entrenamiento (modelo de canales); no hay detalle completo de esa fase ni de evaluacion cuantitativa.
- El remuestreo de la mascara de costa puede alterar la linea de costa generada; el adaptador bloquea las celdas nativas, pero no garantiza fidelidad tras resamplear.
- La generacion en Python usa un generador de numeros aleatorios distinto al del navegador: una semilla del navegador no se reproduce igual en Python.
- El planificador de rutas asume que el juego aporta la estructura fisica (puentes, vados); los canales grandes exigen puente o vado marcados y no se cruzan libremente.
- La generacion en navegador esta limitada a una tesela de 64 × 64 por vez; las regiones grandes requieren el toolkit Python.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no se documentan restricciones adicionales.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a salida numerica de terreno) ni idiomas, al no tratarse de un modelo de lenguaje.
- El modelo de costa verifica el checkpoint inland por SHA-256; mezclar checkpoints de versiones distintas puede fallar o producir resultados incorrectos.
- El alias antiguo `talus-4` selecciona la release de diciembre; hay que fijar explicitamente los checkpoints 4.1 para evitar resultados de la version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/osfv/talus
- Generador en navegador: https://talus.tersalabs.com/#generate
- Planificador de rutas (Riverlands): https://talus.tersalabs.com/riverlands/
- Repositorio GitHub: https://github.com/osfv/talus
- Post de release 4.1: https://blog.tersalabs.com/talus-4-1/
- Paquete toolkit: https://huggingface.co/osfv/talus/resolve/main/talus-4.1.0.zip?download=true
- Paquete Riverlands: https://huggingface.co/osfv/talus/resolve/main/talus-4.1-riverlands.zip?download=true
- Video Headwaters: https://huggingface.co/osfv/talus/resolve/main/media/Headwaters.mp4?download=true
- Checkpoint inland: https://huggingface.co/osfv/talus/resolve/main/checkpoints/talus-4.1-inland.pt
- Checkpoint coast: https://huggingface.co/osfv/talus/resolve/main/checkpoints/talus-4.1-coast.pt
- Checkpoint rivers: https://huggingface.co/osfv/talus/resolve/main/checkpoints/talus-4.1-rivers.pt
- Mascara de ejemplo: https://huggingface.co/osfv/talus/resolve/main/examples/coastline.npy
- Checksums: https://huggingface.co/osfv/talus/resolve/main/SHA256SUMS.txt
- Paquete Talus 4: https://huggingface.co/osfv/talus/resolve/main/talus-4.0.0.zip?download=true
- Generador Talus 4 en navegador: https://talus.tersalabs.com/?model=4#generate
- Guia del motor: https://github.com/osfv/talus/blob/master/docs/talus-4.1/README.md#game-chunks
- Ejemplo de valle en CPU: https://github.com/osfv/talus#build-a-valley-and-cross-it
- Detalle de Riverlands: https://blog.tersalabs.com/talus-4-1/riverlands.html
