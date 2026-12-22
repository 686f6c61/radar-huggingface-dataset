# ruslanmv/autoteach-supertuxkart-play

## Resumen

`ruslanmv/autoteach-supertuxkart-play` es un agente de conduccion para el juego libre SuperTuxKart, desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. El modelo recibe como entrada las ultimas 4 imagenes en primera persona del kart y una vista cenital del minimapa, y produce como salida la accion de giro (steering); la velocidad se delega en una regla fija identica para todos los pilotos, de modo que la evaluacion aisla la capacidad de conduccion.

Tecnicamente es una red neuronal pequena (1,2 millones de parametros) que combina un codificador de imagen MobileNetV3-Small, una CNN dedicada al minimapa y una memoria de 4 fotogramas. Se entreno por imitacion (behavior cloning) a partir de un profesor que completo 20 vueltas de practica en 10 circuitos, con errores pequenos inyectados deliberadamente para que el estudiante aprendiera a recuperarse tras salirse de la pista.

Su relevancia es metodologica mas que de escala: demuestra un flujo completo de "autoteach" (profesor -> estudiante ligero -> evaluacion honesta en pistas no vistas) ejecutable en CPU, con una regla de exito fijada antes del test y un unico pase de evaluacion. El resultado publicado es de 3 vueltas completadas de 6 pistas nuevas y un progreso medio del 67 %, frente al 19 % de un kart que conduce en linea recta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional: MobileNetV3-Small (codificador de imagen) + CNN de minimapa + memoria de 4 fotogramas |
| Parametros totales | 1,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 fotogramas de observacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`model.pth`) con manifiesto JSON y verificacion de hash |

## Arquitectura y entrenamiento

El agente es una red de politica para control continuo discreto: procesa la imagen 3D del juego con MobileNetV3-Small, procesa el minimapa con una CNN independiente, concatena las representaciones de los 4 fotogramas mas recientes y emite la decision de giro. La velocidad no la decide la red, sino una regla simple compartida por todos los pilotos, lo que permite comparar solo el steering.

El entrenamiento es por imitacion de un profesor que completo 20 vueltas de practica repartidas en 10 circuitos. Durante la generacion de datos se anadieron errores pequenos de forma intencionada para que el estudiante aprendiera a corregir la trayectoria tras salirse de la pista (recuperacion). No se menciona RLHF, DPO ni aprendizaje por refuerzo en la informacion disponible. El coste de inferencia declarado es de aproximadamente 1-13 ms por decision en CPU.

## Capacidades

- Conduccion autonoma de un kart en SuperTuxKart a partir de la imagen 3D y el minimapa.
- Generalizacion a circuitos no vistos durante el entrenamiento (3 de 6 vueltas completadas en el test publicado).
- Recuperacion tras salirse de la pista, gracias a los errores inyectados durante la imitacion.
- Ejecucion en CPU con latencia de 1-13 ms por decision.
- Carga segura de pesos con verificacion de hash y carga solo de pesos.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision general, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en imitacion y generalizacion: el paquete incluye el manifiesto de evaluacion, la regla de exito y el comando para reproducir el test, lo que permite estudiar behavior cloning con un protocolo pre-registrado en un entorno de bajo coste.
- Docencia de aprendizaje por imitacion: el flujo profesor -> estudiante -> evaluacion en pistas nuevas sirve como ejemplo practico de diseno experimental y de control de fugas de datos en un curso de machine learning.
- Benchmark de agentes de conduccion en videojuegos: la comparativa contra "drive straight" y "random steering" ofrece una linea base reproducible para medir politicas de steering en pystk2-gymnasium.
- Desarrollo de bots para juegos de carreras: el agente puede integrarse en pystk2-gymnasium (SuperTuxKart como paquete de Python) para prototipar pilotos automaticos y comparar arquitecturas ligeras.
- Demostraciones y divulgacion: el repositorio incluye un video (`evidence.mp4`) de una vuelta completa en snowmountain acelerada 1,4x, util para mostrar resultados de IA en juegos en charlas y articulos.
- Pruebas de despliegue en entornos sin GPU: al ejecutarse en CPU con latencias de milisegundos, es adecuado para validar pipelines de inferencia en tiempo real en maquinas modestas.
- Generacion de datos sinteticos de conduccion: las trayectorias del agente pueden registrarse para analizar recuperacion de errores o para aumentar datasets de entrenamiento de otros pilotos.

## Benchmarks y rendimiento

Test honesto publicado por el autor: 6 pistas no vistas, una vuelta cada una, sin rescate, con la regla de exito escrita antes del test y ejecutado una sola vez.

| Pista | Este AI | Drive straight | Random steering | Teacher (no distribuido) |
|---|---|---|---|---|
| candela_city | 17 % | 17 % | 16 % | 22 % |
| cocoa_temple | vuelta 86,8 s | 3 % | 5 % | vuelta 92,3 s |
| snowmountain | vuelta 83,2 s | 12 % | 19 % | vuelta 82,8 s |
| xr591 | 30 % | 19 % | 21 % | vuelta 84,3 s |
| ravenbridge_mansion | 56 % | 35 % | 35 % | 56 % |
| sandtrack | vuelta 79,6 s | 27 % | 4 % | vuelta 82,2 s |
| Vueltas · progreso medio | 3 de 6 · 67 % | 0 de 6 · 19 % | 0 de 6 · 17 % | 4 de 6 · 80 % |

Veredicto declarado: PASS (3 vueltas, el minimo exigido, y 67 % >= 19 % + 25 %). No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 1,2 M de parametros y el autor reporta ejecucion en CPU.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier GPU de consumo y en CPU; latencia declarada de 1-13 ms por decision en CPU.
- Opciones de despliegue: carga directa con PyTorch (`model.pth` + `student_manifest.json`) e integracion con pystk2-gymnasium; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este AI (Kart Pilot) | 1,2 M | 4 fotogramas + minimapa | 3 de 6 vueltas, 67 % de progreso medio | GPL-3.0 | Hugging Face |
| Drive straight (linea base) | 0 | imagen | 0 de 6 vueltas, 19 % | no aplica | incluido en el test |
| Random steering (linea base) | 0 | imagen | 0 de 6 vueltas, 17 % | no aplica | incluido en el test |
| Teacher (profesor) | no disponible | lee la pista (no distribuido) | 4 de 6 vueltas, 80 % | no disponible | no distribuido |

No se dispone de otros agentes publicados de conduccion en SuperTuxKart en la informacion proporcionada.

## Limitaciones y advertencias

- Se queda atascado en la mitad de las pistas nuevas; candela_city y ravenbridge_mansion tambien detienen al profesor.
- El resultado del test esta en el limite exacto del criterio de exito (3 de 6 vueltas), por lo que la evidencia estadistica es debil.
- Solo controla el giro; la velocidad depende de una regla fija externa al modelo.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, razonamiento general ni multilingues.
- Licencia GPL-3.0: impone obligaciones de copyleft si se distribuye o integra en obras derivadas; conviene revisar su compatibilidad con el uso comercial previsto.
- El proyecto se declara como investigacion offline y diversion en PC propio, y no esta afiliado al equipo de SuperTuxKart.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.
- No hay informacion sobre cuantizacion, sesgos, riesgo de alucinacion ni evaluacion en idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-supertuxkart-play
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- SuperTuxKart: https://supertuxkart.net/
- pystk2-gymnasium: https://github.com/bpiwowar/pystk2-gymnasium
