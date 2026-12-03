# woflo/Luma-T

## Resumen

Luma-T es un modelo generativo especializado en paletas de color, desarrollado por woflo y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje: es un sistema compacto de aproximadamente 663.000 parametros disenado para sugerir, completar, reparar y refinar paletas de color en espacios de gradientes, teclados RGB y disposiciones de iluminacion. Su proposito es asistir al disenador cuando modifica un color de una paleta, proponiendo como deberian adaptarse los demas stops para mantener la coherencia cromatica.

El modelo combina dos componentes: un nucleo de paletas (v4.6) implementado como set transformer de cuatro bloques con 592.220 parametros, y una cabeza de gusto (v7) con 70.415 parametros en forma de ensemble que puntua y filtra las propuestas. Trabaja en espacio de color OKLab, lo que le permite modelar mezclas de componentes plausibles por stop (por ejemplo, un azul mas frio y un violeta mas calido como alternativas validas). Todo el sistema se ejecuta localmente en CPU, sin necesidad de GPU.

Su relevancia actual radica en su enfoque de inferencia local y bajo coste computacional para una tarea creativa concreta, integrado en Neuron, una aplicacion de escritorio de control de iluminacion RGB. Incluye una capa personal opcional que ajusta las puntuaciones segun las decisiones del propietario, y un runtime en Python 3.11 o superior que verifica la integridad de los pesos al cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set transformer de cuatro bloques (nucleo v4.6) + ensemble de puntuacion (cabeza de gusto v7) |
| Parametros totales | Aproximadamente 663.000 (592.220 nucleo + 70.415 cabeza de gusto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa conjuntos de stops, no secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle local con manifiesto `luma-t.json` y verificacion de digest de pesos; formato binario exacto no disponible |

## Arquitectura y entrenamiento

El nucleo v4.6 es un set transformer de cuatro bloques que recibe los stops de la paleta, sus posiciones y el historial de edicion, y predice siete componentes de mezcla por stop en OKLab. Esta formulacion de mezcla permite que varias opciones cromaticas coexistan como plausibles para un mismo stop; cuando un stop ya tiene color asignado, uno de los componentes se centra en ese color. La cabeza de gusto v7 es un ensemble de 70.415 parametros que ordena las ediciones propuestas por el nucleo y decide cuales merecen mostrarse, incluyendo la opcion de recomendar mantener la paleta actual. Un manifiesto comprueba el digest de los pesos del nucleo. La capa personal opcional usa ocho caracteristicas para ajustar las puntuaciones a partir de las ediciones que el propietario acepta o descarta, mediante un diario local.

El entrenamiento del nucleo se baso en gradientes derivados de obras de museo con licencia CC0, rampas y paletas de autoria con terminos de origen registrados, con particiones que mantienen unido cada creador o coleccion. Para v4.6 se continuo el entrenamiento de v4.1 con 6.685 fuentes y un pool de 640.000 ejemplos generados de gradientes y disposiciones. El nucleo practico primero el relleno de colores faltantes y la reparacion de stops alterados, y despues se ajusto con juicios de preferencia. Estos juicios se obtuvieron mediante modelos Claude (principalmente Claude Fable, con contribuciones de Opus y Sonnet), que revisaron las mismas ediciones por separado y en orden inverso, sin conocer que modelo o metodo habia producido cada edicion. El autor justifica el uso de jueces modelo por la dificultad de mantener atencion uniforme en comparaciones manuales prolongadas. El runtime Python revision 6 reutiliza entradas candidatas identicas y agrupa las proyecciones densas, manteniendo un contexto de atencion propio por paleta.

## Capacidades

- Generacion y sugerencia de paletas de color coherentes en espacio OKLab.
- Relleno de stops faltantes en una paleta (tarea `masked`).
- Refinamiento del color de un stop seleccionado (tarea `refine`).
- Seguimiento de una edicion previa: propone como adaptar los demas stops a un cambio ya realizado (tarea `follow`).
- Reparacion de paletas con stops anomalos o desviados (tareas `compose`, `explore`, `edit`).
- Control del alcance de la edicion mediante stops fijados, pesos cero y un presupuesto de desplazamiento en unidades OKLab (`maximum_free_Oklab_displacement`).
- Presentacion de varias alternativas por propuesta, con decision final del usuario sobre cual aplicar.
- Personalizacion opcional del ranking de propuestas mediante una capa local de ocho caracteristicas.
- Soporte de gradientes, teclados y disposiciones de sala en el runtime Python.
- Inferencia local en CPU, sin dependencia de GPU ni de servicios externos.

## Casos de uso

- Edicion asistida de gradientes en herramientas de diseno: cuando el usuario cambia un stop, Luma-T propone como adaptar los stops vecinos manteniendo los extremos fijados, lo que acelera la iteracion sin romper la armonia cromatica.
- Iluminacion RGB de teclados y perifericos: el runtime admite teclados de cinco zonas y repara zonas anomalas (por ejemplo, un coral desviado) ajustando las zonas intermedias mientras conserva los extremos, integrable en Neuron.
- Relleno de paletas incompletas: ante un stop en blanco, la tarea `masked` sugiere un color coherente con el resto de la paleta, util en flujos de generacion automatica de temas.
- Reparacion de paletas heredadas o importadas: la tarea `compose` detecta y suaviza stops fuera de lugar, adecuada para limpiar paletas provenientes de fuentes diversas.
- Disposiciones de iluminacion de sala: el runtime soporta disposiciones de sala, permitiendo generar y ajustar esquemas de color para instalaciones de iluminacion ambiental.
- Prototipado rapido de temas en aplicaciones de escritorio: al ejecutarse en CPU y con aproximadamente 663.000 parametros, puede embeberse en aplicaciones locales sin infraestructura de servidor.
- Personalizacion progresiva del asistente: la capa personal registra las decisiones del usuario en un diario local y ajusta el ranking de propuestas con el uso, sin enviar datos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe evaluaciones cualitativas sobre gradientes construidos a mano (ejemplos de seguimiento, reparacion y conservacion), pero no incluye metricas numericas ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; el autor indica ejecucion local en CPU.
- Compatibilidad con GPU de consumo: no aplica, al no requerir GPU.
- Opciones de despliegue: runtime Python propio (Python 3.11 o superior), instalado como paquete tras descargar el bundle con la CLI de Hugging Face; tambien disponible una demo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles. El runtime revision 6 agrupa proyecciones densas y reutiliza entradas candidatas, lo que sugiere optimizacion para inferencia por lotes, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de paletas con arquitectura de set transformer y este perfil de parametros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; su alcance se limita a paletas de color y tareas relacionadas.
- La evaluacion descrita se centra mayoritariamente en gradientes; el soporte de teclados y disposiciones de sala esta presente en el runtime, pero con menor validacion publica.
- El ajuste por preferencias se realizo con jueces modelo (Claude), lo que puede introducir sesgos cromaticos heredados de esos sistemas y de las obras CC0 empleadas en el entrenamiento.
- La capa personal requiere un diario local de decisiones del usuario; su eficacia depende de la cantidad y calidad de esas interacciones.
- No se publican metricas objetivas de calidad, latencia ni cobertura de casos, lo que dificulta evaluar su comportamiento en produccion.
- Aunque la licencia es Apache 2.0, el autor no detalla restricciones adicionales sobre los datos de entrenamiento derivados de obras de museo; conviene revisar los terminos de origen antes de un uso comercial a gran escala.
- El tamano del repositorio figura como 0.0 GB y el modelo tiene 0 descargas en el momento de la consulta, lo que indica una adopcion muy temprana y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woflo/Luma-T
- Demo en el navegador (Hugging Face Spaces): https://huggingface.co/spaces/woflo/Luma-T
- Proyecto Neuron: https://github.com/worflor/neuron
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
