# orqan137/URLGate-Static-0.1-Hybrid

## Resumen

URLGate-Static-0.1-Hybrid es un clasificador binario de instantáneas HTML orientado a la deteccion de phishing, desarrollado por el usuario orqan137 dentro de la serie URLGate. No es un modelo de lenguaje: se trata de un pipeline clasico de scikit-learn que combina hashing de n-gramas de caracteres (3-5 gramos) sobre texto accionable y visible, un modelo de gradient boosting sobre histogramas de caracteristicas estructurales del DOM (formularios, campos de contrasena, scripts, iframes, recursos externos) y una fusion logistica tardia de ambas ramas. Su proposito es actuar como segunda etapa de una pasarela de seguridad que inspecciona una pagina congelada antes de que un usuario o un agente introduzca datos personales.

La relevancia del modelo reside en su caracter no ejecutable: procesa instantaneas HTML guardadas previamente por un colector aislado, sin descargar recursos, sin ejecutar JavaScript y sin renderizar en navegador. Esto lo hace apto para entornos de agentes automatizados donde cargar un LLM grande para cada URL resulta costoso. El bundle completo ocupa 3,59 MB y la inferencia no realiza ninguna peticion de red, lo que permite despliegue en CPU con memoria predecible.

El modelo se entrena sobre el dataset PhreshPhish v1.0.1 con 430.753 ejemplos de entrenamiento, 15.240 de validacion y 12.475 de calibracion, con un presupuesto de 16.384 caracteres proyectados por muestra. Alcanza un AP de 0,9601 y un P@R=0,9 de 0,8970 en la evaluacion oficial completa, aunque su rendimiento cae drasticamente en escenarios de baja tasa base (0,05%), donde el AP es 0,3434 y el P@R=0,9 solo 0,0175. El autor advierte explicitamente de que no debe presentarse como una mejora incondicional frente al modelo URLGate-Init, que obtiene mejores cifras en las cuatro metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble hibrido: hashing de n-gramas de caracteres (3-5) + gradient boosting sobre histogramas + fusion logistica tardia |
| Parametros totales | no disponible (bundle de 3,59 MB; el modelo Init de la serie tiene 490.945 parametros, este no los declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; presupuesto de 16.384 caracteres proyectados por muestra |
| Tipos de cuantizacion | no aplica (modelo clasico serializado con joblib) |
| Idiomas soportados | no disponible (features de caracteres independientes del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo mantiene tres senales separadas hasta la capa final de calibracion. La primera rama aplica hashing de n-gramas de caracteres de orden 3 a 5 sobre texto accionable y visible extraido del HTML, lo que proporciona features independientes del idioma y de memoria acotada. La segunda rama entrena un modelo de gradient boosting sobre histogramas con caracteristicas estructurales: presencia y conteo de formularios, campos de entrada, campos de contrasena, acciones de formulario externas, scripts, iframes, recursos externos, atributos de manejadores de eventos, longitud de URL y entropia. La tercera etapa es una fusion logistica tardia sobre los logits de ambas ramas, que actua como capa de calibracion.

El entrenamiento utiliza el split oficial URL-HTML de PhreshPhish v1.0.1 (licencia CC BY 4.0) con 430.753 ejemplos de train, 15.240 de validacion y 12.475 de calibracion. El preprocesamiento emplea un `HTMLParser` de Python acotado, sin navegador, sin carga de recursos y sin ejecucion de JavaScript; las URLs malformadas se conservan marcadas con una senal de error de parseo en lugar de descartarse. El split de entrenamiento oficial contiene 498.255 filas con 79.110 HTML truncados y 36 senales de error de parseo; el de test, 168.060 filas con 26.766 truncados y 10 errores. No se aplican tecnicas de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion binaria de instantaneas HTML como phishing o legitimo, con score de riesgo y decision (`allow` u otra).
- Extraccion de evidencia estructural mostrable a un agente: formularios, campos de contrasena, acciones externas, scripts, iframes.
- Deteccion basada en texto accionable y visible mediante hashing de n-gramas de caracteres, independiente del idioma.
- Inferencia completamente offline: cero peticiones de red y cero ejecucion de scripts durante el scoring.
- Integracion como segunda etapa de una cascada de seguridad, escalando casos inciertos del modelo Init sin cargar un LLM.
- API Python simple (`URLGateStatic.inspect(url, saved_html)`) que devuelve decision y risk_score.
- No soporta tool calling, agentes multi-step, vision, audio ni modo de razonamiento; es un clasificador tabular/textual.

## Casos de uso

- Filtrado previo al login en pasarelas de agente: antes de que un agente automatizado rellene credenciales en una pagina, se inspecciona la instantanea HTML congelada y se bloquea si el score de riesgo supera el umbral, sin ejecutar contenido malicioso.
- Escalado de casos inciertos en una cascada de seguridad: cuando el modelo URLGate-Init devuelve una puntuacion ambigua, se enruta la instantanea a este modelo para obtener una segunda senal estructural sin coste de LLM.
- Analisis de formularios de carga de datos personales: la rama estructural detecta campos de contrasena, acciones de formulario externas y recursos de terceros, util para decidir si se permite introducir datos.
- Aumento de sistemas de seguridad de navegador existentes: se aporta evidencia estructural explicable (conteo de iframes, scripts, campos) que el sistema anfitrion puede mostrar o registrar.
- Procesamiento por lotes de corpus de phishing para investigacion: clasificacion offline de grandes conjuntos de instantaneas HTML ya recogidas, con memoria de CPU predecible y sin dependencias de GPU.
- Pre-filtro en pipelines de cuarentena de correo o descargas: inspeccionar el HTML adjunto o la pagina guardada antes de permitir cualquier interaccion sensible, manteniendo el aislamiento del colector.

## Benchmarks y rendimiento

| Condicion | AP | P@R=0,9 |
|---|---:|---:|
| Oficial completo | 0,9601 | 0,8970 |
| Tasa base 0,05%, media de replicas | 0,3434 | 0,0175 |

Comparacion con URLGate-Init (modelo solo URL, 490.945 parametros) en la misma membresia oficial completa:

| Modelo | AP (completo) | P@R=0,9 (completo) | AP (0,05%) | P@R=0,9 (0,05%) |
|---|---:|---:|---:|---:|
| URLGate-Static-0.1-Hybrid | 0,9601 | 0,8970 | 0,3434 | 0,0175 |
| URLGate-Init-0.1-0.5M | 0,9700 | 0,9383 | 0,4274 | 0,0300 |

El autor senala que Static puntua por debajo de Init en las cuatro metricas y no debe describirse como mejora incondicional. Los umbrales provienen de los roles oficiales de entrenamiento y no se ajustan sobre el test oficial. La latencia de scoring registrada excluye el parseo HTML, por lo que no debe presentarse como latencia extremo a extremo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU.
- Memoria RAM: predecible y baja, coherente con un bundle de 3,59 MB y features de hashing acotadas.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: si, en CPU convencional.
- Opciones de despliegue: Python con numpy, pandas, scikit-learn y joblib; script `inference.py` incluido; serializacion joblib.
- Latencia y throughput: no disponibles de forma extremo a extremo (el dato del autor excluye el parseo HTML).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AP (completo) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| URLGate-Static-0.1-Hybrid | Clasificador HTML hibrido | no disponible | 16.384 caracteres | 0,9601 | Apache 2.0 | Hugging Face |
| URLGate-Init-0.1-0.5M | Clasificador solo URL | 490.945 | no aplica | 0,9700 | no disponible | Hugging Face |
| SpecularNet / PhishLang | Referencia citada por el autor | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que este es un modelo nuevo entrenado sobre datos oficiales, no una reproduccion exacta de SpecularNet ni PhishLang, por lo que la comparacion con esos sistemas no dispone de cifras en la informacion proporcionada.

## Limitaciones y advertencias

- El HTML estatico no revela mutacion posterior del DOM, flujos activados por clic, redirecciones, service workers ni comportamiento de red en tiempo de ejecucion.
- El parser acotado puede truncar paginas inusualmente grandes y perder reparaciones del DOM especificas de navegador.
- El hashing de caracteres puede aprender artefactos de recoleccion y no permite explicar pesos individuales de n-gramas como evidencia causal.
- La rama estructural puede evadirse modificando el marcado sin alterar el comportamiento enganoso.
- No inspecciona capturas de pantalla, identidad de marca, DNS, TLS, antiguedad de dominio ni inteligencia de amenazas actual.
- Un score bajo no verifica el sitio en vivo; nunca deben introducirse credenciales reales solo porque el modelo devuelva `allow`.
- Riesgo de falsos positivos y negativos elevado en tasas base muy bajas: P@R=0,9 cae a 0,0175 en el escenario del 0,05%.
- La politica combinada de cascada con Init no ha sido evaluada y no forma parte del score reportado.
- Licencia Apache 2.0 permite uso comercial, pero el dataset PhreshPhish (CC BY 4.0) exige atribucion y respeto a sus terminos de investigacion anti-phishing; el bundle no redistribuye el corpus HTML.
- Solo debe alimentarse con instantaneas obtenidas por un colector aislado; no apuntar a URLs en vivo ni ejecutar contenido para preparar la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/URLGate-Static-0.1-Hybrid
- Listado de la serie URLGate: https://huggingface.co/orqan137
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Paper de referencia (arXiv): https://arxiv.org/abs/2507.10854
