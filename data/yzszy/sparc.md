# YZsZY/SPARC

## Resumen

SPARC es un framework de generacion de video con control de camara desarrollado por investigadores de la Universidad de Zhejiang, LIGHTSPEED y HKUST(GZ). Su propuesta central es convertir la auto-atencion nativa de los transformers de difusion de video preentrenados en un mecanismo unificado para el control de camara y la memoria persistente de escena, mediante una poda de atencion guiada por geometria.

El modelo no anade modulos de control ni de memoria entrenables: en su lugar, restringe los tokens observados a aquellos historicamente correspondientes en terminos geometricos y al contexto espaciotemporal local, manteniendo atencion densa unicamente en las regiones no observadas. El sesgo de atencion consciente de la correspondencia y el posicionamiento historico invariante al orden permiten recuperar informacion a traves de huecos temporales largos.

La relevancia practica radica en que, segun el autor, combina adherencia precisa a la trayectoria de camara, consistencia al revisitar zonas de la escena y fidelidad visual, con una aceleracion de inferencia superior a 50x cuando se combina con destilacion en cuatro pasos. El repositorio ocupa 17,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video con poda de auto-atencion guiada por geometria |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repositorio: 17,4 GB) |

## Arquitectura y entrenamiento

SPARC parte de un transformer de difusion de video preentrenado y modifica su mecanismo de auto-atencion. La idea clave es que la conectividad de la atencion puede actuar simultaneamente como condicionamiento geometrico para el control de camara y como direccionamiento espacial para la recuperacion de memoria historica. La asimetria del diseno responde a que reconstruir contenido ya observado y sintetizar regiones nuevas tienen requisitos contextuales distintos: los tokens observados se restringen a tokens historicos geometricamente correspondientes y a contexto espaciotemporal local, mientras que las regiones no observadas conservan atencion densa.

Sobre esa base se anaden dos componentes: un sesgo de atencion consciente de la correspondencia y un posicionamiento historico invariante al orden, que permiten una recuperacion estable a traves de intervalos temporales largos. El framework no introduce modulos aprendibles adicionales de control ni de memoria. La model card indica que los experimentos se realizaron con destilacion en cuatro pasos para alcanzar la aceleracion de inferencia citada; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por trayectoria de camara, con adherencia precisa al movimiento especificado.
- Memoria persistente de escena: capacidad de revisitar regiones ya generadas manteniendo consistencia visual.
- Control de camara integrado en la atencion nativa del transformer de difusion, sin modulos de control externos.
- Poda agresiva de atencion con reduccion sustancial del coste computacional.
- Aceleracion de inferencia superior a 50x combinada con destilacion en cuatro pasos.
- Generacion de video de largo horizonte temporal (long-horizon).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio o modo de pensamiento.

## Casos de uso

- Previsualizacion arquitectonica y de interiores: generar recorridos de camara por una escena manteniendo coherencia al volver sobre habitaciones ya mostradas, gracias a la memoria historica de SPARC.
- Creacion de contenido para videojuegos y mundos virtuales: producir clips de camara controlada sobre entornos sinteticos que sirvan como referencia o material de fondo.
- Publicidad y cinematografia virtual: definir trayectorias de camara precisas sin reentrenar modulos de control, reduciendo el coste de iteracion gracias a la aceleracion de inferencia.
- Prototipado rapido de planos: explorar multiples movimientos de camara sobre una misma escena y comparar resultados con latencias bajas.
- Generacion de datasets sinteticos de video: crear secuencias con trayectorias conocidas para entrenar modelos de odometria visual, SLAM o estimacion de pose.
- Edicion y extension de video existente: revisitar zonas de una escena generada previamente para insertar o ampliar contenido consistente.
- Demostraciones interactivas de bajo coste: desplegar generacion de video controlada en entornos con recursos limitados aprovechando la poda de atencion y la destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cualitativamente mejoras en adherencia a camara, consistencia al revisitar y fidelidad visual, asi como una aceleracion de inferencia superior a 50x con destilacion en cuatro pasos, sin cifras comparativas detalladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 17,4 GB, lo que da una referencia del orden de magnitud de los pesos, pero no se especifica la VRAM necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; se trata de un modelo de difusion de video, no de un modelo de lenguaje).
- Latencia y throughput: no disponible, salvo la aceleracion relativa superior a 50x con destilacion en cuatro pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARC | no disponible | no disponible | no disponible (aceleracion >50x con destilacion en 4 pasos) | Apache 2.0 | Hugging Face (YZsZY/SPARC) |
| Alternativas de generacion de video con control de camara | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion visual en regiones no observadas: la atencion densa se mantiene precisamente en esas zonas, por lo que la fidelidad depende de la calidad del modelo de difusion base.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es linguistico, por lo que las capacidades multilingues no aplican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo de difusion preentrenado sobre el que se construye SPARC, que no se detallan en la informacion disponible.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y la fecha de creacion es muy reciente; no hay evidencia publica de validacion independiente.
- No se especifican requisitos de hardware ni formatos de pesos, lo que dificulta planificar el despliegue.
- El identificador arXiv (2611.34064) y las fechas del repositorio corresponden a finales de 2026; debe confirmarse la disponibilidad y vigencia de los enlaces antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YZsZY/SPARC
- Project page: https://zju3dv.github.io/SPARC/
- Video (YouTube): https://zju3dv.github.io/SPARC/#video
- arXiv: https://arxiv.org/abs/2611.34064
- Pagina del autor Zesong Yang: https://yzszy.github.io/
- Pagina del autor Weikai Chen: https://chenweikai.github.io/
- Pagina del autor Yuan Li: https://y-u-a-n-l-i.github.io/
- Pagina del autor Jiaxin Huang: https://jaceyhuang.github.io/
- Pagina del autor Lutao Jiang: https://lutao2021.github.io/
- Pagina del autor Zhaopeng Cui: https://zhpcui.github.io/
- Perfil de Liyuan Cui en Google Scholar: https://scholar.google.com/citations?user=WhwTrhcAAAAJ&hl=zh-CN
- Pagina del autor Hujun Bao: http://www.cad.zju.edu.cn/home/bao
