# rakaar1312/inkling-looped-lens-p2

## Resumen

`rakaar1312/inkling-looped-lens-p2` no es un modelo de lenguaje en sentido estricto, sino un conjunto de tensores congelados (readout maps) que constituyen la entrada de raghavendra en la fase 2 del NDIF Looped Lens Challenge. El paquete permite leer una activacion concreta de una visita (capa) determinada del modelo Inkling y proyectarla al espacio de vocabulario aplicando la normalizacion de salida y la head del propio modelo base.

El repositorio contiene cinco mapas de lectura asociados a las visitas 34, 43, 44, 45 y 46, cada uno con una operacion distinta (sumas de predicciones RMS-normalizadas, Jacobianos densos, mapas afines con correccion de bajo rango, residuales escalados y atenuacion de direcciones de formato). El tamano del repositorio es de 0,1 GB y la licencia es MIT.

Su relevancia es acotada: se trata de una herramienta experimental de interpretabilidad mecanistica orientada a competiciones de circuitos y lecturas internas, no de un modelo desplegable para generacion de texto. No incluye pesos del modelo base ni prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de lectura (readout maps) sobre activaciones de un modelo base denominado Inkling; no es un modelo generativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | tensores congelados (formato exacto no disponible; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura de red neuronal propia: es un conjunto de transformaciones lineales y afines que actuan sobre una activacion extraida de una visita concreta del modelo Inkling. Cada mapa corresponde a una visita distinta: la visita 34 suma dos predicciones RMS-normalizadas de mapas afines con correcciones de bajo rango; la 43 aplica un Jacobiano denso; la 44 aplica un mapa afin con correccion de bajo rango entrenado al final de la pregunta; la 45 suma una prediccion residual escalada y atenua dos direcciones de formato; y la 46 unicamente atenua dos direcciones de formato.

El pipeline de lectura aplica la normalizacion de salida propia de Inkling y su head de vocabulario al vector transformado. El paquete incluye ademas un vector entero que agrupa variantes ortograficas equivalentes del vocabulario tras pasar a minusculas y recortar espacios, usando valores negativos para tokens especiales, con el fin de devolver diez grafias distintas. No se especifican datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO, ya que los mapas se entrenan de forma supervisada sobre activaciones del modelo base.

## Capacidades

- Lectura de activaciones internas de una visita concreta del modelo Inkling en la posicion indicada por el runner.
- Proyeccion de la activacion transformada al espacio de vocabulario mediante la head del modelo base.
- Agrupacion de variantes ortograficas equivalentes del vocabulario para devolver diez grafias distintas.
- Soporte de cinco operaciones diferenciadas por visita (afin con bajo rango, Jacobiano denso, residual escalado, atenuacion de direcciones de formato).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: no es un modelo generativo.
- Requiere el codigo de submission correspondiente para su uso; los tensores por si solos no son operativos.

## Casos de uso

- Analisis de interpretabilidad mecanistica en el NDIF Looped Lens Challenge: usar los mapas de las visitas 34, 43, 44, 45 y 46 para inspeccionar que conceptos o respuestas candidatas se activan en cada visita de Inkling.
- Investigacion sobre circuitos internos: comparar las predicciones de las cinco visitas para estudiar como evoluciona la representacion de una respuesta a lo largo de las capas.
- Extraccion de top-10 de grafias candidatas: emplear el vector de agrupacion de variantes ortograficas para obtener diez formas distintas de un mismo token y analizar la distribucion de probabilidad.
- Validacion de tecnicas de lectura (logit lens y variantes): contrastar mapas afines con correccion de bajo rango frente a Jacobianos densos para evaluar que metodo preserva mejor la informacion semantica.
- Reproduccion de resultados de la submission: ejecutar el codigo del challenge con estos tensores para verificar la SHA-256 `ffa12efefb25e580c1d1cdc38f4d426492264e3249c8d97c648c0c67c1c44ab9`.
- Estudio de direcciones de formato: analizar el efecto de atenuar dos direcciones de formato en las visitas 45 y 46 para entender sesgos de formato en la salida del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB en disco, pero la inferencia requiere cargar el modelo base Inkling, cuyo tamano no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Inkling, no del paquete de mapas.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante el codigo de submission del NDIF Looped Lens Challenge.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (readout maps para interpretabilidad en el NDIF Looped Lens Challenge).

## Limitaciones y advertencias

- Los tensores contienen unicamente los mapas de lectura: no incluyen el modelo base Inkling ni prompts, por lo que no son utilizables de forma autonoma.
- Los propios autores advierten de que estos lectores son experimentales y pueden no distinguir conceptos intermedios de respuestas probables.
- Requieren el codigo de submission correspondiente para funcionar; sin el, los tensores no tienen utilidad practica.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ya que no es un modelo generativo.
- La licencia MIT permite uso comercial, modificacion y redistribucion con atribucion, pero el uso practico esta limitado por la dependencia del modelo base Inkling y su propio regimen de licencia.
- El vector de agrupacion de variantes ortograficas asume normalizacion por minusculas y recorte de espacios, lo que puede fusionar tokens que en algunos contextos serian distintos.

## Enlaces

- Hugging Face: https://huggingface.co/rakaar1312/inkling-looped-lens-p2
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
