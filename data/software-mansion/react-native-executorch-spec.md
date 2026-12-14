# software-mansion/react-native-executorch-spec

## Resumen

`software-mansion/react-native-executorch-spec` no es un modelo de lenguaje, sino un repositorio de especificaciones legibles por máquina para el ecosistema de repositorios de modelos de `react-native-executorch`. Lo mantiene Software Mansion, el estudio responsable de React Native Reanimated y de la librería `react-native-executorch`, que permite ejecutar modelos de IA en dispositivos móviles mediante el runtime ExecuTorch de PyTorch. El repositorio contiene el contrato técnico que deben cumplir los `config.json` y las model cards de cada modelo publicado bajo la organización `software-mansion` en Hugging Face.

El problema que resuelve es la falta de uniformidad en los metadatos de los modelos empaquetados en formato `.pte`: sin un esquema común, cada repositorio podía describir sus particiones de cuantización, sus backends o sus ficheros de pesos de forma distinta, lo que rompía la validación automática y la carga programática. Este repositorio actúa como fuente de verdad para el esquema JSON, la tabla de precisiones y la plantilla de model card.

Es relevante ahora porque la IA en el borde (on-device) en React Native depende de artefactos predecibles: la app debe saber qué fichero descargar, con qué precisión y con qué backend antes de instanciar el modelo. Al versionar el esquema con URLs `$id` estables, se garantiza que los `config.json` antiguos sigan validando aunque el esquema evolucione.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de especificaciones, no modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | definidos en `precisions.json` como particion autoritativa de tokens de precision para nombres de fichero (valores concretos no disponibles en la informacion proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene `config.schema.json`, `precisions.json`, `MODEL_CARD.md` y `README.md`; los pesos de los modelos del ecosistema se distribuyen como `.pte`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos ni proceso de entrenamiento. Su contenido son artefactos de especificacion. `config.schema.json` es un JSON Schema que valida los ficheros `config.json` por backend que acompanan a cada `.pte`. `precisions.json` define la particion autoritativa entre cuantizado y no cuantizado para los tokens de precision usados en los nombres de fichero. `MODEL_CARD.md` es la plantilla que debe seguir la model card de cada repositorio de modelo del ecosistema.

La innovacion tecnica es de gobernanza de artefactos: el esquema se referencia mediante `$schema` desde cada `config.json` del ecosistema, y los cambios incompatibles reciben un nuevo `$id` URL mientras el anterior se mantiene disponible para que los ficheros existentes sigan validando. Esto habilita validacion continua en CI y carga programatica fiable en la app.

## Capacidades

- Validacion de esquema de los `config.json` por backend que acompanan a cada fichero `.pte`.
- Definicion de la particion cuantizado/no cuantizado para los tokens de precision en nombres de fichero.
- Estandarizacion de las model cards de todos los repositorios de modelos bajo `software-mansion`.
- Versionado de esquema con `$id` estables y retrocompatibilidad de validacion.
- Fuente de verdad editable centralizada para el ecosistema `react-native-executorch`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Validacion en CI de repositorios de modelos: un pipeline puede descargar `config.schema.json` y validar cada `config.json` publicado antes de aprobar un release, evitando que un modelo roto llegue a los clientes.
- Carga programatica en la app React Native: la app lee `config.json` validado contra el esquema para decidir backend, fichero y precision antes de instanciar el modelo en ExecuTorch, reduciendo errores en tiempo de ejecucion.
- Resolucion de ficheros por precision: `precisions.json` permite mapear de forma determinista un token de precision a su variante cuantizada o no cuantizada, util para seleccionar el artefacto segun la memoria del dispositivo.
- Plantilla de documentacion: `MODEL_CARD.md` se usa como base para generar la model card de cada nuevo modelo, garantizando campos y estructura homogeneos en todo el ecosistema.
- Migracion controlada de esquema: al introducir un cambio incompatible, el nuevo `$id` convive con el antiguo, permitiendo que apps con versiones anteriores sigan validando sus `config.json` sin romperse.
- Auditoria de metadatos: un equipo de plataforma puede inspeccionar `precisions.json` y el esquema para verificar que los modelos publicados cumplen las politicas internas de cuantizacion y backend.
- Integracion en tooling de terceros: cualquier herramienta que consuma modelos de `react-native-executorch` puede apoyarse en el esquema publicado para generar tipos o validadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni evaluaciones de modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo; no se ejecuta inferencia sobre este repositorio).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: el repositorio se consume como artefacto de validacion (descarga de `config.schema.json`, `precisions.json` y `MODEL_CARD.md`); los modelos del ecosistema se despliegan en dispositivo via `react-native-executorch` sobre el runtime ExecuTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Uso |
|---|---|---|---|---|
| `software-mansion/react-native-executorch-spec` | Especificacion | JSON Schema, tabla de precisiones, plantilla de model card | Apache 2.0 | Validacion y gobernanza de artefactos del ecosistema |
| Repositorios de modelo bajo `software-mansion` | Modelos empaquetados | Pesos `.pte` y `config.json` por backend | Segun cada modelo | Inferencia on-device en React Native |
| `react-native-executorch` (GitHub) | Libreria | Codigo de integracion con ExecuTorch | no disponible | Ejecucion de modelos en apps React Native |

No se dispone de otros repositorios de especificacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no puede usarse para inferencia.
- Los valores concretos de `precisions.json` y del esquema no estan detallados en la informacion proporcionada; hay que consultar los ficheros del repositorio.
- La utilidad del repositorio depende de que los repositorios de modelos del ecosistema mantengan sus `config.json` y model cards sincronizados con la especificacion.
- Cambios incompatibles exigen crear un nuevo `$id` y mantener el anterior; ignorar esta practica rompe la validacion de ficheros existentes.
- Licencia Apache 2.0: permisiva para uso comercial, pero requiere conservar avisos de copyright y licencia; no se han documentado restricciones adicionales.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia de adopcion externa.
- No se han identificado sesgos, riesgos de alucinacion ni limitaciones de idioma porque no hay modelo subyacente; cualquier evaluacion de ese tipo debe hacerse sobre los modelos concretos del ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/react-native-executorch-spec
- Repositorio GitHub de react-native-executorch: https://github.com/software-mansion/react-native-executorch
- Organizacion en Hugging Face: https://huggingface.co/software-mansion
